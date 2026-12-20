# TEP Textile AI Skills

**Release:** 1.1.0  
**Publisher:** Textile Exporters Pakistan (TEP)  
**Platforms:** ChatGPT, Claude, Gemini and compatible agent runtimes.

A modular library of textile-business AI skills with instructions, supporting knowledge, workflows, templates, examples and tests.

## Release status
- **Textile Export Assistant:** expanded starter implementation for Pakistan-based textile exporters; requires domain review before commercial deployment.
- **Nine additional skills:** registry and directory scaffolds only. They are not yet production-ready.

## Repository structure
- `registry/`: skill registry and schema.
- `standards/`: authoring, safety and platform adaptation standards.
- `shared-knowledge/`: common textile and export references.
- `skills/`: ten skill directories.
- `scripts/` and `tests/`: structural validation and automated tests.

## Quick start
1. Open `skills/textile-export-assistant/SKILL.md`.
2. Load its relevant supporting files from `knowledge/`, `workflows/`, `templates/` and `examples/`.
3. Use the instructions in your AI platform's supported custom-instruction, project-knowledge or skill mechanism.
4. Review outputs before using them in live transactions.

Run checks:
```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

## Important
Skills must not invent buyer details, prices, shipment status, regulations, HS classifications, certificates or customs requirements. Verify current requirements with the relevant authority, bank, carrier, buyer or qualified professional. Human approval is required before external commitments or filings.

See `CHANGELOG.md` for release history.
