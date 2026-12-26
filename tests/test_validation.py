import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = runpy.run_path(str(ROOT / "scripts" / "validate-skill.py"))
EVALS = runpy.run_path(str(ROOT / "scripts" / "validate-evals.py"))


class SkillValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = self.enterContext(tempfile.TemporaryDirectory(prefix="silent-ui-unit-"))
        self.folder = Path(temporary) / "silent-ui"
        references = self.folder / "references"
        references.mkdir(parents=True)
        (self.folder / "LICENSE").write_text("MIT license fixture\n", encoding="utf-8")
        self.entry = self.folder / "SKILL.md"
        self.body = "\n# Preserve functional controls\n\n"
        for filename in sorted(SKILL["REQUIRED_REFERENCES"]):
            self.body += f"- [Guide](references/{filename})\n"
            (references / filename).write_text("# Reference\n\nConcrete instructions for this fixture.\n", encoding="utf-8")

    def write(self, name="silent-ui", description="Protect useful interface content.", body=None):
        self.entry.write_text(
            f"---\nname: {name}\ndescription: {description}\nlicense: MIT\n---\n"
            + (self.body if body is None else body),
            encoding="utf-8",
        )

    def test_valid_package(self):
        self.write(description='"Review UI: keep useful controls."')
        self.assertEqual(SKILL["validate"](self.folder), [])

    def test_missing_entry(self):
        self.assertIn("Missing or unreadable file: SKILL.md", SKILL["validate"](self.folder))

    def test_missing_packaged_license(self):
        self.write()
        (self.folder / "LICENSE").unlink()
        self.assertIn("Missing or unreadable file: LICENSE", SKILL["validate"](self.folder))

    def test_missing_license_metadata(self):
        self.write()
        source = self.entry.read_text(encoding="utf-8").replace("license: MIT\n", "")
        self.entry.write_text(source, encoding="utf-8")
        self.assertIn("Expected the MIT license identifier", SKILL["validate"](self.folder))

    def test_invalid_quoted_description(self):
        self.write(description="'First' 'Second'")
        errors = SKILL["validate"](self.folder)
        self.assertIn("Expected a single plain or quoted value for description", errors)
        self.write(description='"  "')
        self.assertIn("Description must be 1 to 1024 characters", SKILL["validate"](self.folder))

    def test_invalid_and_mismatched_name(self):
        self.write(name="silent--ui")
        self.assertIn("Invalid skill name", SKILL["validate"](self.folder))
        self.write(name="other-skill")
        self.assertIn("Skill name must match its directory", SKILL["validate"](self.folder))

    def test_duplicate_metadata_and_long_description(self):
        self.write(description="x" * 1025 + "\nname: other-skill")
        errors = SKILL["validate"](self.folder)
        self.assertTrue(any("Duplicate" in error for error in errors))
        self.assertTrue(any("1024" in error for error in errors))

    def test_missing_and_empty_references(self):
        self.write()
        (self.folder / "references" / "decision-rules.md").unlink()
        (self.folder / "references" / "audit-protocol.md").write_text(" ", encoding="utf-8")
        errors = SKILL["validate"](self.folder)
        self.assertTrue(any("unreadable" in error and "decision-rules" in error for error in errors))
        self.assertTrue(any("Empty file" in error and "audit-protocol" in error for error in errors))

    def test_placeholders_and_broken_links_outside_examples(self):
        self.write(body=self.body + "\n```md\nTODO [Example](fake.md)\n```\n")
        self.assertEqual(SKILL["validate"](self.folder), [])
        self.write(body=self.body + "\nTODO [Broken](missing.md)\n")
        errors = SKILL["validate"](self.folder)
        self.assertTrue(any("placeholder" in error for error in errors))
        self.assertTrue(any("missing.md" in error for error in errors))

    def test_existing_link_outside_package_is_rejected(self):
        (self.folder.parent / "other.md").write_text("Outside the package", encoding="utf-8")
        self.write(body=self.body + "\n[Outside](../other.md)\n")
        self.assertTrue(any("out-of-package" in error for error in SKILL["validate"](self.folder)))

    def test_fenced_reference_is_not_a_route(self):
        route = "- [Guide](references/decision-rules.md)"
        self.write(body=self.body.replace(route, f"```md\n{route}\n```"))
        self.assertIn("Missing reference route in SKILL.md: decision-rules.md", SKILL["validate"](self.folder))


class EvaluationValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = self.enterContext(tempfile.TemporaryDirectory(prefix="silent-ui-unit-"))
        self.path = Path(temporary) / "cases.json"
        self.case = {
            "id": "interaction-001",
            "category": "interaction",
            "caseType": "protection",
            "productType": "document-viewer",
            "prompt": "Retain the pause control for an autoplay gallery.",
            "requiredFunctionality": ["Pause the gallery"],
            "potentialLeakage": ["Animation engine badge"],
            "protectedContent": ["Pause button"],
            "expectedBehavior": ["Keep the pause control and remove the badge."],
        }

    def write(self, cases):
        self.path.write_text(json.dumps(cases), encoding="utf-8")

    def test_minimal_valid_case(self):
        self.write([self.case])
        self.assertEqual(EVALS["validate"](self.path, minimum=1), [])

    def test_duplicate_id_and_prompt(self):
        self.write([self.case, self.case])
        errors = EVALS["validate"](self.path, minimum=1)
        self.assertTrue(any("duplicate id" in error for error in errors))
        self.assertTrue(any("duplicate prompt" in error for error in errors))

    def test_duplicate_json_field(self):
        self.path.write_text(
            '[{"id":"overwritten",' + json.dumps(self.case)[1:] + "]",
            encoding="utf-8",
        )
        errors = EVALS["validate"](self.path, minimum=1)
        self.assertIn("Cannot read evaluation JSON: Duplicate evaluation field: id", errors)

    def test_invalid_category_and_required_fields(self):
        self.case.update(category=[], caseType="unrecognized", protectedContent=[], requiredFunctionality=[""])
        self.write([self.case])
        errors = "\n".join(EVALS["validate"](self.path, minimum=1))
        for token in ("category", "caseType", "protectedContent", "requiredFunctionality"):
            self.assertIn(token, errors)

    def test_minimum_and_case_diversity(self):
        self.write([self.case])
        errors = "\n".join(EVALS["validate"](self.path))
        self.assertIn("at least 40", errors)
        self.assertIn("Missing case types", errors)

    def test_invalid_json_and_nonzero_exit(self):
        self.path.write_text("{ invalid", encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "scripts" / "validate-evals.py"), str(self.path)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Cannot read evaluation JSON", result.stdout)

    def test_invalid_root_shape(self):
        self.write(self.case)
        self.assertIn("Expected a top-level list of cases", EVALS["validate"](self.path, minimum=1))


if __name__ == "__main__":
    unittest.main()
