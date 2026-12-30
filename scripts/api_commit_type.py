#!/usr/bin/env python3
"""Choose the commit type of a generated-client update from the spec and the Rust API.

Reads the spec report (scripts/api_change_report.py compare) and the public-API
diff of the regenerated tree against its base commit (scripts/check_public_api.sh),
and prints step outputs for generate-client.yml. release-plz bumps the version
from the commit type, so this decides whether an update ships as breaking.

Each source sees what the other cannot. The spec report misses a change the
generator makes on its own, such as a renamed enum variant; the Rust diff misses
a wire change that keeps the types, such as a removed value of a string field.
The commit type is the stronger of the two.

Breaking in Rust: a model export, function, struct field, enum variant, trait
impl or derive that is gone, a changed field type or variant payload, and a
changed function signature. An operation that only gains optional parameters is
not breaking: it is called through its builder.

A new public field (struct literals) or enum variant (exhaustive ``match``) can
strictly break code too. Those count as ``feat``, as in the spec report.
"""

import argparse
import json
import re
import sys
from pathlib import Path

STRENGTH = ("chore", "feat", "feat!")
SOURCES = ("source_files_added", "source_files_removed", "source_files_modified")
MAX_LISTED = 40


def split_top_level(text):
    """Split a parameter list on the commas outside brackets."""
    parts, depth, start = [], 0, 0
    for index, char in enumerate(text):
        # `->` closes nothing
        if char in "<([{":
            depth += 1
        elif char in ")]}" or char == ">" and text[index - 1:index] != "-":
            depth -= 1
        elif char == "," and depth == 0:
            parts.append(text[start:index])
            start = index + 1
    parts.append(text[start:])
    return [part.strip() for part in parts if part.strip()]


def operation(signature):
    """(parameters by name, the rest) of an API operation, or None for any other function."""
    match = re.match(r"pub async fn (?:r#)?\w+\s*\((.*)\)\s*(->.*)$", signature)
    if not match:
        return None
    parameters = dict(re.split(r"\s*:\s*", part, maxsplit=1) for part in split_top_level(match.group(1)) if ":" in part)
    # Every operation takes the configuration, and only operations are rendered as builders.
    if parameters.get("configuration") != "&configuration::Configuration":
        return None
    return parameters, match.group(2)


def only_gains_optional_parameters(before, after):
    old, new = operation(before), operation(after)
    if old is None or new is None or old[1] != new[1]:
        return False
    if any(new[0].get(name) != kind for name, kind in old[0].items()):
        return False
    return all(kind.startswith("Option<") for name, kind in new[0].items() if name not in old[0])


def rust_breaks(diff):
    """(what is gone, what changed) in the public Rust API, as readable lines."""
    gone, changed = [], []
    gone += [f"model {name}" for name in diff["model_exports_removed"]]
    current = {(f["file"], f["name"]): f["signature"] for f in diff["public_functions_added_or_signature_changed"]}
    for function in diff["public_functions_removed_or_signature_changed"]:
        where = f"{function['file']}: {function['name']}"
        after = current.get((function["file"], function["name"]))
        if after is None:
            gone.append(f"function {where}")
        elif not only_gains_optional_parameters(function["signature"], after):
            changed.append(f"signature of {where}")
    for field in diff["public_model_field_changes"]:
        name = f"{field['model']}.{field['field']}"
        if field["registry"] is None:
            continue
        if field["current"] is None:
            gone.append(f"field {name}")
        else:
            changed.append(f"type of {name}: {field['registry']} -> {field['current']}")
    for enum in diff["public_enum_variant_changes"]:
        gone += [f"variant {enum['enum']}::{variant}" for variant in enum["removed"]]
    for payload in diff["public_enum_variant_payload_changes"]:
        changed.append(f"payload of {payload['enum']}::{payload['variant']}")
    for impls in diff["public_trait_impl_changes"]:
        gone += [f"{header} ({impls['type']})" for header in impls["removed"]]
    for derive in diff["public_derive_changes"]:
        lost = sorted(set(derive["registry"] or []) - set(derive["current"] or []))
        if lost:
            gone.append(f"derive of {derive['type']}: {', '.join(lost)}")
    return gone, changed


def rust_commit_type(diff):
    if any(rust_breaks(diff)):
        return "feat!"
    return "feat" if any(diff["counts"].values()) or any(diff[key] for key in SOURCES) else "chore"


def markdown(gone, changed):
    lines = ["### Breaking changes in the Rust API", ""]
    if not gone and not changed:
        return "\n".join(lines + ["None found by `scripts/check_public_api.sh`."])
    listed = [f"gone: {item}" for item in gone] + [f"changed: {item}" for item in changed]
    # Indented, so that it is a Markdown code block whatever a name contains.
    lines += [f"    {item[:300]}" for item in listed[:MAX_LISTED]]
    if len(listed) > MAX_LISTED:
        lines += ["", f"And {len(listed) - MAX_LISTED} more: see `public-api-diff.json` in the artifact."]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("spec_report", type=Path, help="report.json of api_change_report.py compare")
    parser.add_argument("rust_diff", type=Path, help="public-api-diff.json of check_public_api.sh")
    parser.add_argument("--markdown-output", type=Path, required=True)
    args = parser.parse_args(argv)
    spec = json.loads(args.spec_report.read_text())
    diff = json.loads(args.rust_diff.read_text())
    gone, changed = rust_breaks(diff)
    kinds = {"spec": spec["commit_type"], "Rust API": rust_commit_type(diff)}
    args.markdown_output.write_text(markdown(gone, changed) + "\n")
    print(f"commit_type={max(kinds.values(), key=STRENGTH.index)}")
    print(f"removals_flagged={str(bool(spec['removals_flagged'] or gone)).lower()}")
    print(", ".join(f"{source}: {kind}" for source, kind in kinds.items()), file=sys.stderr)


if __name__ == "__main__":
    main()
