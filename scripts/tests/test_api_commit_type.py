import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api_commit_type import main, markdown, rust_breaks, rust_commit_type

LISTS = ("source_files_added", "source_files_removed", "source_files_modified", "model_exports_added",
         "model_exports_removed", "public_functions_added_or_signature_changed",
         "public_functions_removed_or_signature_changed", "public_model_field_changes",
         "public_enum_variant_changes", "public_derive_changes", "serde_field_attribute_changes",
         "public_enum_variant_payload_changes", "public_trait_impl_changes")


def diff(**changes):
    result = {**{key: [] for key in LISTS}, **changes}
    result["counts"] = {key: len(result[key]) for key in LISTS if not key.startswith("source_files")}
    return result


def signature(before, after, file="apis/models_api.rs", name="list_models"):
    def entry(text):
        return [{"file": file, "name": name, "signature": text}] if text else []
    return diff(public_functions_removed_or_signature_changed=entry(before),
                public_functions_added_or_signature_changed=entry(after))


def operation(parameters="", answer="Result<(), Error<E>>"):
    return ("pub async fn list_models( configuration: &configuration::Configuration, "
            f"{parameters}options: Option<&timvw_rust_runtime::RequestOptions>, ) -> {answer}")


class RustCommitTypeTests(unittest.TestCase):
    def test_nothing_changed_is_chore_and_additions_are_feat(self):
        self.assertEqual(rust_commit_type(diff()), "chore")
        for name, case in {
            "docs in a source": diff(source_files_modified=["models/a.rs"]),
            "model": diff(model_exports_added=["New"]),
            "function": signature(None, operation()),
            "field": diff(public_model_field_changes=[
                {"file": "f", "model": "M", "field": "x", "registry": None, "current": "Option<String>"}]),
            "variant": diff(public_enum_variant_changes=[
                {"file": "f", "enum": "E", "added": ["New"], "removed": []}]),
            "derive": diff(public_derive_changes=[
                {"file": "f", "type": "T", "registry": ["Clone"], "current": ["Clone", "Default"]}]),
            "derives of a new type": diff(public_derive_changes=[
                {"file": "f", "type": "T", "registry": None, "current": ["Clone"]}]),
        }.items():
            with self.subTest(name):
                self.assertEqual(rust_breaks(case), ([], []))
                self.assertEqual(rust_commit_type(case), "feat")

    def test_what_is_gone_or_changed_is_breaking(self):
        for expected, case in {
            "model Old": diff(model_exports_removed=["Old"]),
            "function apis/models_api.rs: list_models": signature(operation(), None),
            "field M.x": diff(public_model_field_changes=[
                {"file": "f", "model": "M", "field": "x", "registry": "String", "current": None}]),
            # What timvw-rust 0.43.0 did without any change to the schema.
            "variant PersonalityEnum::Text": diff(public_enum_variant_changes=[
                {"file": "f", "enum": "PersonalityEnum", "added": ["String"], "removed": ["Text"]}]),
            "impl From<String> for T (T)": diff(public_trait_impl_changes=[
                {"file": "f", "type": "T", "added": [], "removed": ["impl From<String> for T"]}]),
            "derive of T: Default": diff(public_derive_changes=[
                {"file": "f", "type": "T", "registry": ["Clone", "Default"], "current": ["Clone"]}]),
        }.items():
            with self.subTest(expected):
                self.assertEqual(rust_breaks(case), ([expected], []))
                self.assertEqual(rust_commit_type(case), "feat!")
        for expected, case in {
            "type of M.x: Option<String> -> String": diff(public_model_field_changes=[
                {"file": "f", "model": "M", "field": "x", "registry": "Option<String>", "current": "String"}]),
            "payload of E::A": diff(public_enum_variant_payload_changes=[
                {"file": "f", "enum": "E", "variant": "A", "registry": "(String)", "current": "(i64)"}]),
            "signature of models/m.rs: new": signature(
                "pub fn new(a: String) -> M", "pub fn new(a: String, b: Option<String>) -> M", "models/m.rs", "new"),
        }.items():
            with self.subTest(expected):
                self.assertEqual(rust_breaks(case), ([], [expected]))
                self.assertEqual(rust_commit_type(case), "feat!")

    def test_an_operation_may_gain_optional_parameters_only(self):
        before = operation("id: &str, ")
        fine = operation("limit: Option<i64>, id: &str, tags: Option<std::collections::HashMap<String, String>>, ")
        self.assertEqual(rust_commit_type(signature(before, fine)), "feat")
        for name, after in {
            "required": operation("id: &str, user: &str, "),
            "removed": operation("limit: Option<i64>, "),
            "type": operation("id: i64, "),
            "answer": operation("id: &str, ", "Result<String, Error<E>>"),
        }.items():
            with self.subTest(name):
                self.assertEqual(rust_commit_type(signature(before, after)), "feat!")

    def run_main(self, spec, rust):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "report.json").write_text(json.dumps(spec))
            (root / "rust.json").write_text(json.dumps(rust))
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
                main([str(root / "report.json"), str(root / "rust.json"), "--markdown-output", str(root / "rust.md")])
            return output.getvalue().splitlines(), (root / "rust.md").read_text()

    def test_the_stronger_source_decides_and_either_flags_a_removal(self):
        renamed = diff(public_enum_variant_changes=[{"file": "f", "enum": "E", "added": ["B"], "removed": ["A"]}])
        added = diff(model_exports_added=["New"])
        spec = {"commit_type": "feat", "removals_flagged": False}
        outputs, text = self.run_main(spec, renamed)
        self.assertEqual(outputs, ["commit_type=feat!", "removals_flagged=true"])
        self.assertIn("    gone: variant E::A\n", text)
        outputs, text = self.run_main({"commit_type": "feat!", "removals_flagged": True}, added)
        self.assertEqual(outputs, ["commit_type=feat!", "removals_flagged=true"])
        self.assertIn("None found", text)
        self.assertEqual(self.run_main(spec, added)[0], ["commit_type=feat", "removals_flagged=false"])
        self.assertEqual(self.run_main({**spec, "commit_type": "chore"}, diff())[0],
                         ["commit_type=chore", "removals_flagged=false"])

    def test_a_long_list_is_cut(self):
        text = markdown([f"model M{i}" for i in range(45)], [])
        self.assertIn("And 5 more", text)
        self.assertEqual(text.count("gone: "), 40)


if __name__ == "__main__":
    unittest.main()
