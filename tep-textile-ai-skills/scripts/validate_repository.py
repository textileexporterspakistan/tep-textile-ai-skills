from pathlib import Path
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

registry_path = ROOT / "registry/skills.json"
registry = json.loads(registry_path.read_text(encoding="utf-8"))
check(len(registry.get("skills", [])) == 10, "Registry must contain exactly 10 Release 1 skills.")

ids = set()
for entry in registry["skills"]:
    sid = entry["id"]
    check(sid not in ids, f"Duplicate skill id: {sid}")
    ids.add(sid)
    skill_file = ROOT / entry["path"]
    check(skill_file.is_file(), f"Missing SKILL.md: {entry['path']}")
    if skill_file.is_file():
        body = skill_file.read_text(encoding="utf-8")
        check(body.startswith("# "), f"{sid}: SKILL.md must start with a heading.")
        check("## Purpose" in body or "## Role" in body, f"{sid}: missing purpose/role section.")
        if entry["status"] == "implemented-starter":
            for required in ["knowledge", "workflows", "templates", "examples", "tests"]:
                folder = skill_file.parent / required
                check(folder.is_dir() and any(folder.iterdir()), f"{sid}: missing content in {required}/")

tea = ROOT / "skills/textile-export-assistant"
for rel in [
    "knowledge/export-order-data-model.md",
    "knowledge/terms-and-document-boundaries.md",
    "workflows/buyer-enquiry-to-quotation.md",
    "workflows/order-readiness-review.md",
    "templates/enquiry-intake.md",
    "templates/export-readiness-matrix.csv",
    "templates/order-exception-log.md",
    "examples/towel-enquiry-example.md",
    "tests/test-cases.md",
    "tests/expected-behaviour.json",
    "knowledge/pakistan-export-operating-context.md",
    "knowledge/textile-product-category-intake.md",
    "knowledge/source-register.md",
    "workflows/pakistan-export-order-lifecycle.md",
    "workflows/product-specific-review.md",
    "templates/pakistan-export-readiness-checklist.md",
    "templates/product-specification-summary.md",
    "templates/export-shipment-status-update.md",
    "tests/evaluation-prompts.md"
]:
    check((tea / rel).is_file(), f"Textile Export Assistant missing {rel}")

if errors:
    print("VALIDATION FAILED")
    for err in errors:
        print(f"- {err}")
    sys.exit(1)
print("VALIDATION PASSED")
print(f"Registry entries: {len(registry['skills'])}")
print("Implemented starter skill: textile-export-assistant")
print("Note: behavioural test cases still require model/human evaluation.")
