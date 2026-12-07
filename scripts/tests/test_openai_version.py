import importlib.util
import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("openai_version", ROOT / "scripts/openai_version.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

CARGO = """[package]
name = "openai-client-base"
version.workspace = true
edition = "2021"

[package.metadata.docs.rs]
all-features = true

[dependencies]
openai-client-base-common = { workspace = true }

[workspace]
members = ["crates/common", "crates/chat"]

[workspace.package]
version = "0.37.0"
edition = "2021"

[workspace.dependencies]
openai-client-base-common = { path = "crates/common", version = "=0.37.0", default-features = false }
openai-client-base-chat = { path = "crates/chat", version = "=0.37.0", default-features = false }
serde = "1"
"""

LOCK = """[[package]]
name = "openai-client-base"
version = "0.37.0"
dependencies = [
 "openai-client-base-common",
]

[[package]]
name = "openai-client-base-common"
version = "0.37.0"
dependencies = [
 "serde",
]

[[package]]
name = "serde"
version = "1.0.0"
source = "registry+https://github.com/rust-lang/crates.io-index"
"""

CHANGELOG = """# Changelog

## [Unreleased]

## [0.38.0](https://github.com/genai-rs/openai-client-base/compare/v0.37.0...v0.38.0) - 2026-12-08

### Added

- something

## [0.37.0](https://github.com/genai-rs/openai-client-base/compare/v0.36.2...v0.37.0) - 2026-11-19
"""


def workspace_version(cargo):
    return tomllib.loads(cargo)["workspace"]["package"]["version"]


class RecordTests(unittest.TestCase):
    def test_adds_section_and_keeps_versions(self):
        result = MODULE.record(CARGO, "2.3.0", "20261207")
        data = tomllib.loads(result)
        self.assertEqual(data["package"]["metadata"]["openai"], {"version": "2.3.0", "spec-date": "20261207"})
        self.assertEqual(data["package"]["version"], {"workspace": True})
        self.assertEqual(workspace_version(result), "0.37.0")
        self.assertEqual(data["workspace"]["dependencies"]["serde"], "1")

    def test_updates_existing_section(self):
        once = MODULE.record(CARGO, "2.3.0", "20261207")
        twice = MODULE.record(once, "2.3.0", "20261209")
        self.assertEqual(MODULE.recorded(twice), ("2.3.0", "20261209"))
        self.assertEqual(twice.count(MODULE.METADATA_SECTION), 1)

    def test_rejects_unexpected_dates(self):
        for bad in ["", "2026-12-07", "20261307", "2026120"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                MODULE.record(CARGO, "2.3.0", bad)

    def test_reads_version_from_spec(self):
        self.assertEqual(MODULE.version_from_spec('{"openapi":"3.1.0","info":{"version":"2.3.0"}}'), "2.3.0")
        with self.assertRaises(ValueError):
            MODULE.version_from_spec('{"info":{"version":"v2"}}')

    def test_rejects_unexpected_versions(self):
        for bad in ["", "v2.3.0", "2.3", "2.3.0-rc.1", "2.3.0\nx"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                MODULE.record(CARGO, bad, "20261207")

    def test_repository_files_are_supported(self):
        cargo = (ROOT / "Cargo.toml").read_text()
        spec_version = MODULE.version_from_spec((ROOT / "openapi.json").read_text())
        result = MODULE.stamp_cargo(MODULE.record(cargo, spec_version, "20261207"))
        version = workspace_version(result)
        self.assertRegex(version, rf"^\d+\.\d+\.\d+\+openai\.{spec_version}\.20261207$")
        base = version.split("+", 1)[0]
        pins = {
            name: dep["version"]
            for name, dep in tomllib.loads(result)["workspace"]["dependencies"].items()
            if name.startswith("openai-client-base-")
        }
        self.assertEqual(len(pins), len(tomllib.loads(cargo)["workspace"]["members"]))
        self.assertEqual(set(pins.values()), {f"={base}"})
        lock = MODULE.stamp_lock((ROOT / "Cargo.lock").read_text(), version)
        crates = [p for p in tomllib.loads(lock)["package"] if p["name"].startswith("openai-client-base")]
        self.assertEqual(len(crates), len(pins) + 1)
        self.assertEqual({p["version"] for p in crates}, {version})


class StampTests(unittest.TestCase):
    def test_without_recorded_version_nothing_changes(self):
        self.assertIsNone(MODULE.stamped_version(CARGO))
        self.assertEqual(MODULE.stamp_cargo(CARGO), CARGO)

    def test_adds_build_metadata_to_workspace_version(self):
        cargo = MODULE.record(CARGO, "2.3.0", "20261207").replace('version = "0.37.0"', 'version = "0.38.0"')
        cargo = cargo.replace('"=0.37.0"', '"=0.38.0"')
        result = MODULE.stamp_cargo(cargo)
        self.assertEqual(workspace_version(result), "0.38.0+openai.2.3.0.20261207")
        # Only the workspace version changes; the pins stay plain.
        self.assertEqual(MODULE.recorded(result), ("2.3.0", "20261207"))
        self.assertEqual(result.count('version = "=0.38.0"'), 2)
        self.assertIn("version.workspace = true", result)

    def test_pins_written_with_metadata_go_back_to_plain(self):
        cargo = MODULE.record(CARGO, "2.3.0", "20261207").replace(
            '"=0.37.0"', '"=0.37.1+openai.2.3.0.20261119"'
        ).replace('version = "0.37.0"', 'version = "0.37.1+openai.2.3.0.20261119"')
        result = MODULE.stamp_cargo(cargo)
        self.assertEqual(workspace_version(result), "0.37.1+openai.2.3.0.20261207")
        self.assertEqual(result.count('version = "=0.37.1"'), 2)
        self.assertNotIn("20261119", result)

    def test_replaces_previous_build_metadata(self):
        # After a release, main carries the old metadata; release-plz keeps it
        # on bump, so the release PR must swap in the newly recorded spec.
        cargo = MODULE.record(CARGO, "2.4.0", "20261209").replace(
            'version = "0.37.0"', 'version = "0.37.1+openai.2.3.0.20261207"'
        )
        result = MODULE.stamp_cargo(cargo)
        self.assertEqual(workspace_version(result), "0.37.1+openai.2.4.0.20261209")

    def test_is_idempotent(self):
        cargo = MODULE.stamp_cargo(MODULE.record(CARGO, "2.3.0", "20261207"))
        self.assertEqual(MODULE.stamp_cargo(cargo), cargo)

    def test_lock_updates_workspace_crates_only(self):
        result = MODULE.stamp_lock(LOCK, "0.38.0+openai.2.3.0.20261207")
        versions = {p["name"]: p["version"] for p in tomllib.loads(result)["package"]}
        self.assertEqual(versions["openai-client-base"], "0.38.0+openai.2.3.0.20261207")
        self.assertEqual(versions["openai-client-base-common"], "0.38.0+openai.2.3.0.20261207")
        self.assertEqual(versions["serde"], "1.0.0")
        self.assertEqual(MODULE.stamp_lock(result, "0.38.0+openai.2.3.0.20261207"), result)

    def test_changelog_entry_and_link_follow_the_stamped_version(self):
        version = "0.38.0+openai.2.3.0.20261207"
        result = MODULE.stamp_changelog(CHANGELOG, version)
        self.assertIn(
            f"## [{version}](https://github.com/genai-rs/openai-client-base"
            f"/compare/v0.37.0...v{version}) - 2026-12-08",
            result,
        )
        # Older entries are untouched, and re-stamping is a no-op.
        self.assertIn("compare/v0.36.2...v0.37.0) - 2026-11-19", result)
        self.assertEqual(MODULE.stamp_changelog(result, version), result)

    def test_changelog_restamp_replaces_old_metadata(self):
        once = MODULE.stamp_changelog(CHANGELOG, "0.38.0+openai.2.3.0.20261207")
        twice = MODULE.stamp_changelog(once, "0.38.0+openai.2.3.0.20261209")
        self.assertIn("## [0.38.0+openai.2.3.0.20261209](", twice)
        self.assertIn("...v0.38.0+openai.2.3.0.20261209)", twice)
        self.assertNotIn("20261207", twice)


class ReleasePrTextTests(unittest.TestCase):
    BODY = (
        "## openai-client-base 0.37.1+openai.2.3.0.20261119 → 0.38.0+openai.2.3.0.20261119\n"
        "[since v0.37.1+openai.2.3.0.20261119](https://x/compare/v0.37.1+openai.2.3.0.20261119...HEAD)\n"
        "## [0.38.0+openai.2.3.0.20261119](https://x/compare/v0.37.1+openai.2.3.0.20261119"
        "...v0.38.0+openai.2.3.0.20261119) - 2026-12-07\n"
    )

    def test_old_metadata_is_replaced_in_title_and_body(self):
        title, body = MODULE.release_pr_text(
            "chore: release version 0.38.0+openai.2.3.0.20261119", self.BODY, "0.38.0+openai.2.3.0.20261207"
        )
        self.assertEqual(title, "chore: release version 0.38.0+openai.2.3.0.20261207")
        self.assertIn("→ 0.38.0+openai.2.3.0.20261207\n", body)
        self.assertIn("## [0.38.0+openai.2.3.0.20261207](", body)
        self.assertIn("...v0.38.0+openai.2.3.0.20261207)", body)
        # The previous release keeps its own metadata.
        self.assertEqual(body.count("0.37.1+openai.2.3.0.20261119"), 4)

    def test_plain_version_gets_metadata_but_not_inside_other_versions(self):
        body = "0.37.1 → 0.38.0\n[0.38.0](https://x/compare/v0.37.1...v0.38.0)\n10.38.0 0.38.0.1 0.38.0+x\n"
        title, result = MODULE.release_pr_text("chore: release version 0.38.0", body, "0.38.0+openai.2.3.0.20261207")
        self.assertEqual(title, "chore: release version 0.38.0+openai.2.3.0.20261207")
        self.assertIn("0.37.1 → 0.38.0+openai.2.3.0.20261207\n", result)
        self.assertIn("...v0.38.0+openai.2.3.0.20261207)", result)
        self.assertIn("10.38.0 0.38.0.1 0.38.0+x", result)

    def test_unchanged_when_already_stamped_or_another_version(self):
        stamped = "chore: release version 0.38.0+openai.2.3.0.20261207"
        self.assertEqual(MODULE.release_pr_text(stamped, "b", "0.38.0+openai.2.3.0.20261207"), (stamped, "b"))
        other = "chore: release version 0.39.0"
        self.assertEqual(MODULE.release_pr_text(other, "b", "0.38.0+openai.2.3.0.20261207"), (other, "b"))
        self.assertEqual(MODULE.release_pr_text("chore: deps", "b", "0.38.0+x"), ("chore: deps", "b"))


class WorkflowTests(unittest.TestCase):
    def test_stamp_runs_on_release_prs_and_commits_as_a_bot(self):
        import yaml

        workflow = yaml.safe_load((ROOT / ".github/workflows/release-version-metadata.yml").read_text())
        job = workflow["jobs"]["stamp"]
        self.assertIn("automated/release-plz/", job["if"])
        run = "\n".join(step.get("run", "") for step in job["steps"])
        self.assertIn("openai_version.py stamp", run)
        self.assertIn("--lock Cargo.lock", run)
        self.assertIn('user.name "github-actions[bot]"', run)
        self.assertIn('"chore: add the OpenAI spec version as build metadata"', run)
        self.assertIn("openai_version.py pr-text", run)
        # release-plz's branch prefix (release-plz.toml) is what the job matches.
        config = tomllib.loads((ROOT / "release-plz.toml").read_text())
        self.assertEqual(config["workspace"]["pr_branch_prefix"], "automated/release-plz/")


if __name__ == "__main__":
    unittest.main()
