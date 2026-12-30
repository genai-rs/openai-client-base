import os
import subprocess
import textwrap
import tomllib
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


class APIChangeWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.workflow = yaml.safe_load((ROOT / ".github/workflows/generate-client.yml").read_text())
        self.steps = self.workflow["jobs"]["generate"]["steps"]

    def named(self, name):
        return next((index, step) for index, step in enumerate(self.steps) if step.get("name") == name)

    def test_baseline_report_order_and_evidence_artifact(self):
        baseline_i, baseline = self.named("Capture API change baseline")
        generate_i, _ = self.named("Generate client")
        candidate_i, candidate = self.named("Compare generated API with baseline")
        report_artifact_i, report_artifact = self.named("Upload API change review evidence")
        pr_i, pr = self.named("Create Pull Request")

        self.assertLess(baseline_i, generate_i)
        self.assertLess(generate_i, candidate_i)
        self.assertLess(candidate_i, report_artifact_i)
        self.assertLess(report_artifact_i, pr_i)
        self.assertEqual(report_artifact["if"], "always()")
        self.assertIn("before.json", report_artifact["with"]["path"])
        self.assertIn("after.json", report_artifact["with"]["path"])
        self.assertIn("report.json", report_artifact["with"]["path"])
        self.assertIn("report.md", report_artifact["with"]["path"])
        self.assertIn("report.md", candidate["run"])
        self.assertIn("GITHUB_STEP_SUMMARY", candidate["run"])
        # The spec and the Rust API both count: the script takes the stronger one.
        self.assertIn("ALLOW_API_CHANGES=1 scripts/check_public_api.sh HEAD", candidate["run"])
        self.assertIn("scripts/api_commit_type.py", candidate["run"])
        self.assertIn("public-api-diff.json", report_artifact["with"]["path"])
        self.assertIn("rust-api.md", report_artifact["with"]["path"])
        self.assertIn("steps.api-report.outputs.rust_api", pr["with"]["body"])
        self.assertIn("actions/runs/${{ github.run_id }}", pr["with"]["body"])
        self.assertNotIn("automerge", pr["with"]["labels"])
        self.assertIn("removals_flagged", pr["with"]["draft"])
        self.assertIn("&& 'always-true'", pr["with"]["draft"])
        self.assertIn("stays in draft", pr["with"]["body"])
        # release-plz bumps from the commit message (rebase merges), so the
        # report's commit type goes into the commit and the title.
        self.assertTrue(pr["with"]["commit-message"].startswith("${{ steps.api-report.outputs.commit_type }}: "))
        self.assertTrue(pr["with"]["title"].startswith("${{ steps.api-report.outputs.commit_type }}: "))

        self.assertNotIn("Enable auto-merge for generated PR", [s.get("name") for s in self.steps])
        # Generation is not gated on whether a consumer of this crate compiles.
        workflow_text = (ROOT / ".github/workflows/generate-client.yml").read_text().lower()
        self.assertNotIn("downstream", workflow_text)
        self.assertFalse((ROOT / "scripts/check-downstream.sh").exists())
        _, cleanup = self.named("Disable existing generated PR auto-merge")
        self.assertLess(self.named("Check for changes")[0], self.steps.index(cleanup))
        self.assertLess(self.steps.index(cleanup), pr_i)
        self.assertIn("--disable-auto", cleanup["run"])
        self.assertIn("--remove-label automerge", cleanup["run"])
        self.assertIn("has_automerge_label=", cleanup["run"])
        self.assertIn("Could not read generated PR labels", cleanup["run"])

    def test_failing_tests_leave_a_draft_pr_and_a_failed_run(self):
        verify_i, verify = self.named("Verify generation succeeded")
        report_i, _ = self.named("Compare generated API with baseline")
        tests_i, tests = self.named("Run tests")
        artifact_i, artifact = self.named("Upload API change review evidence")
        pr_i, pr = self.named("Create Pull Request")
        fail_i, fail = self.named("Fail when the tests failed")
        self.assertEqual([verify_i, report_i, tests_i, artifact_i, pr_i, fail_i],
                         sorted([verify_i, report_i, tests_i, artifact_i, pr_i, fail_i]))
        self.assertEqual(fail_i, len(self.steps) - 1)
        # Compiling a test can fail like running one, so neither blocks the report.
        self.assertNotIn("cargo test", verify["run"])
        self.assertNotIn("--all-targets", verify["run"])
        self.assertIn("tests.log", artifact["with"]["path"])
        self.assertIn("steps.tests.outputs.passed != 'true'", pr["with"]["draft"])
        self.assertIn("steps.tests.outputs.summary", pr["with"]["body"])
        self.assertEqual(fail["if"], "steps.tests.outputs.passed != 'true'")
        self.assertIn("exit 1", fail["run"])

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "target/reports/api-change").mkdir(parents=True)
            cargo = root / "cargo"
            cargo.write_text(textwrap.dedent("""\
                #!/usr/bin/env bash
                [ "$1" = "$CARGO_FAILS" ] || exit 0
                echo "error: $1 failed"
                echo "thread 'smoke' panicked at tests/smoke.rs:1:1:"
                echo 'missing field `has_more`'
                exit 101
            """))
            cargo.chmod(0o755)
            for fails in ("", "clippy", "test"):
                with self.subTest(fails=fails):
                    output, summary = root / "output", root / "summary"
                    output.write_text("")
                    summary.write_text("")
                    env = {**os.environ, "PATH": f"{root}{os.pathsep}{os.environ['PATH']}", "CARGO_FAILS": fails,
                           "GITHUB_OUTPUT": str(output), "GITHUB_STEP_SUMMARY": str(summary)}
                    result = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c", tests["run"]],
                                            cwd=root, env=env, text=True, capture_output=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    if not fails:
                        self.assertEqual(output.read_text(), "passed=true\n")
                        continue
                    self.assertTrue(output.read_text().startswith("passed=false\nsummary<<EOF-"))
                    for text in (output.read_text(), summary.read_text()):
                        self.assertIn(f"    error: {fails} failed", text)
                        self.assertIn("    missing field `has_more`", text)

    def test_report_reads_the_fetched_json_spec(self):
        fetch = (ROOT / "scripts/fetch_spec.sh").read_text()
        self.assertIn('SPEC_URL="https://raw.githubusercontent.com/openai/openai-openapi/main/openapi.json"', fetch)
        self.assertIn('SPEC_PATH="$PROJECT_ROOT/openapi.json"', fetch)
        for name in ("Capture API change baseline", "Compare generated API with baseline"):
            _, step = self.named(name)
            self.assertIn("--spec openapi.json", step["run"])
            self.assertIn("--source-url https://raw.githubusercontent.com/openai/openai-openapi/main/openapi.json",
                          step["run"])
        _, pr = self.named("Create Pull Request")
        self.assertIn("openapi.json", pr["with"]["add-paths"].split())
        self.assertIn("openapi.json", self.named("Check for changes")[1]["run"])

    def test_label_api_failure_blocks_update_and_success_removes_before_update(self):
        _, cleanup = self.named("Disable existing generated PR auto-merge")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            log = root / "gh.log"
            gh = root / "gh"
            gh.write_text(textwrap.dedent("""\
                #!/usr/bin/env python3
                import os
                import sys
                from pathlib import Path
                args = sys.argv[1:]
                with Path(os.environ['GH_LOG']).open('a') as output:
                    output.write(' '.join(args) + '\\n')
                if args[:2] == ['pr', 'list']:
                    print('42')
                elif args[:2] == ['pr', 'view'] and 'autoMergeRequest' in args:
                    print('false')
                elif args[:2] == ['pr', 'view'] and 'labels' in args:
                    if os.environ.get('GH_LABELS_FAIL') == '1':
                        print('GitHub API returned 503', file=sys.stderr)
                        sys.exit(1)
                    print('true')
                elif args[:2] == ['pr', 'edit']:
                    pass
                elif args[:2] == ['pr', 'create']:
                    pass
                else:
                    sys.exit('unexpected gh args: ' + repr(args))
            """))
            gh.chmod(0o755)

            def run_update(fail_labels):
                log.unlink(missing_ok=True)
                env = {**os.environ, "PATH": f"{root}{os.pathsep}{os.environ['PATH']}",
                       "GH_LOG": str(log), "GH_TOKEN": "mock-token",
                       "GH_LABELS_FAIL": "1" if fail_labels else "0"}
                result = subprocess.run(["bash", "-euo", "pipefail", "-c", cleanup["run"]],
                                        env=env, text=True, capture_output=True)
                if result.returncode == 0:
                    subprocess.run([str(gh), "pr", "create"], env=env, check=True, capture_output=True)
                return result, log.read_text().splitlines()

            failure, failure_calls = run_update(fail_labels=True)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("Could not read generated PR labels", failure.stderr)
            self.assertFalse(any("pr edit" in call or "pr create" in call for call in failure_calls))

            success, success_calls = run_update(fail_labels=False)
            self.assertEqual(success.returncode, 0, success.stderr)
            self.assertLess(success_calls.index("pr edit 42 --remove-label automerge"),
                            success_calls.index("pr create"))

    def test_release_plz_keeps_manual_review_and_links_generation_evidence(self):
        with (ROOT / "release-plz.toml").open("rb") as source:
            config = tomllib.load(source)
        body = config["workspace"]["pr_body"]
        self.assertIn("automatic api compatibility checks are disabled", body.lower())
        self.assertIn("api-change-report", body)
        self.assertIn("designated senior reviewer approval", body)
        self.assertIn("workflow artifact", body)


if __name__ == "__main__":
    unittest.main()
