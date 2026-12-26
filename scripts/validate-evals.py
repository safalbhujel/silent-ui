"""Check the Silent UI evaluation dataset schema and coverage."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "accessibility", "controls", "copy", "credibility", "decorative", "feature",
    "guidance", "interaction", "marketing", "status", "structure", "technical",
}
CASE_TYPES = {"ambiguous", "exception", "leakage", "modification", "protection"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LISTS = ("requiredFunctionality", "potentialLeakage", "protectedContent", "expectedBehavior")


def unique_fields(pairs: list[tuple[str, object]]) -> dict[str, object]:
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"Duplicate evaluation field: {key}")
        fields[key] = value
    return fields


def validate(path: Path, minimum: int = 40) -> list[str]:
    try:
        cases = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    except (OSError, UnicodeError, ValueError) as error:
        return [f"Cannot read evaluation JSON: {error}"]

    if not isinstance(cases, list):
        return ["Expected a top-level list of cases"]
    errors = []
    if len(cases) < minimum:
        errors.append(f"Expected at least {minimum} cases, found {len(cases)}")

    seen_ids = set()
    seen_prompts = set()
    seen_types = set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            errors.append(f"Case {index}: expected an object")
            continue
        case_id = case.get("id")
        label = f"Case {index}"
        if not isinstance(case_id, str) or not SLUG.fullmatch(case_id):
            errors.append(f"{label}: invalid id")
        elif case_id in seen_ids:
            errors.append(f"{label}: duplicate id {case_id}")
        else:
            seen_ids.add(case_id)
            label = case_id

        case_type = case.get("caseType")
        if isinstance(case_type, str) and case_type in CASE_TYPES:
            seen_types.add(case_type)
        else:
            errors.append(f"{label}: invalid caseType")
        category = case.get("category")
        if not isinstance(category, str) or category not in CATEGORIES:
            errors.append(f"{label}: invalid category")
        product = case.get("productType")
        if not isinstance(product, str) or not SLUG.fullmatch(product):
            errors.append(f"{label}: invalid productType")

        prompt = case.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            errors.append(f"{label}: missing prompt")
        else:
            key = " ".join(prompt.casefold().split())
            if key in seen_prompts:
                errors.append(f"{label}: duplicate prompt")
            seen_prompts.add(key)

        for field in LISTS:
            values = case.get(field)
            if not isinstance(values, list) or not values or any(
                not isinstance(value, str) or not value.strip() for value in values
            ):
                errors.append(f"{label}: {field} must contain non-empty strings")

    if minimum >= 40 and (missing := CASE_TYPES.difference(seen_types)):
        errors.append(f"Missing case types: {', '.join(sorted(missing))}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", nargs="?", type=Path, default=ROOT / "evals" / "cases.json")
    errors = validate(parser.parse_args().dataset)
    for error in errors:
        print(f"ERROR {error}")
    if not errors:
        print("Silent UI evaluation schema and coverage checks passed.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
