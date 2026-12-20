from pathlib import Path
import json, unittest

ROOT = Path(__file__).resolve().parents[1]

class RepositoryTests(unittest.TestCase):
    def test_registry_has_ten_unique_skills(self):
        data = json.loads((ROOT / "registry/skills.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in data["skills"]]
        self.assertEqual(len(ids), 10)
        self.assertEqual(len(ids), len(set(ids)))

    def test_first_skill_has_required_sections(self):
        text = (ROOT / "skills/textile-export-assistant/SKILL.md").read_text(encoding="utf-8")
        for section in ["## Role", "## Primary capabilities", "## Operating principles",
                        "## Intake: identify the job", "## Standard output format",
                        "## Escalation and limitations", "## Quality check before responding"]:
            self.assertIn(section, text)

    def test_first_skill_has_supporting_assets(self):
        base = ROOT / "skills/textile-export-assistant"
        for folder in ["knowledge", "workflows", "templates", "examples", "tests"]:
            self.assertTrue(any((base / folder).iterdir()), folder)

    def test_scaffolded_skills_are_not_misrepresented_as_ready(self):
        data = json.loads((ROOT / "registry/skills.json").read_text(encoding="utf-8"))
        scaffolded = [s for s in data["skills"] if s["status"] == "scaffolded"]
        self.assertEqual(len(scaffolded), 9)

    def test_export_assistant_has_pakistan_and_product_playbooks(self):
        base = ROOT / "skills/textile-export-assistant"
        required = [
            "knowledge/pakistan-export-operating-context.md",
            "knowledge/textile-product-category-intake.md",
            "knowledge/source-register.md",
            "workflows/pakistan-export-order-lifecycle.md",
            "workflows/product-specific-review.md",
            "templates/pakistan-export-readiness-checklist.md",
            "templates/product-specification-summary.md",
            "templates/export-shipment-status-update.md",
            "tests/evaluation-prompts.md",
        ]
        for rel in required:
            self.assertTrue((base / rel).is_file(), rel)

    def test_pakistan_guidance_mentions_bank_confirmation(self):
        text = (ROOT / "skills/textile-export-assistant/knowledge/pakistan-export-operating-context.md").read_text(encoding="utf-8")
        self.assertIn("Authorized Dealer", text)
        self.assertIn("universally required", text)

if __name__ == "__main__":
    unittest.main()
