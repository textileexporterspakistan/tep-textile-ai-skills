# TEP Textile AI Skills

**Release:** 1.0.0  
**Maintainer:** Textile Exporters Pakistan (TEP)  
**Scope:** Textile-industry skills for ChatGPT, Claude, Gemini, and compatible agent runtimes.

TEP Textile AI Skills is a modular library of specialised textile-business capabilities. Each skill is a reusable instruction package with workflows, reference knowledge, templates, examples, and tests. It is not a claim that every skill is already connected to live company systems.

## Release 1 skills

| ID | Skill | Release status |
|---|---|---|
| `textile-export-assistant` | Textile Export Assistant | Expanded Pakistan textile export operations starter (review required) |
| `textile-product-knowledge` | Textile Product Knowledge | Scaffolded |
| `textile-costing-quotation` | Textile Costing & Quotation | Scaffolded |
| `textile-buyer-finder` | Textile Buyer Finder | Scaffolded |
| `textile-merchandising-assistant` | Textile Merchandising Assistant | Scaffolded |
| `textile-production-planner` | Textile Production Planner | Scaffolded |
| `textile-quality-inspector` | Textile Quality Inspector | Scaffolded |
| `textile-procurement-assistant` | Textile Procurement Assistant | Scaffolded |
| `textile-export-documentation` | Textile Export Documentation | Scaffolded |
| `textile-marketing-strategist` | Textile Marketing Strategist | Scaffolded |

“Scaffolded” means the directory and metadata are reserved, not that the skill is complete or production-ready.

## Repository layout

```text
tep-textile-ai-skills/
├── README.md
├── LICENSE
├── VERSION
├── registry/
│   ├── skills.json
│   └── skill.schema.json
├── standards/
│   ├── skill-authoring-standard.md
│   ├── safety-and-reliability.md
│   └── platform-adaptation.md
├── shared-knowledge/
│   ├── textile-glossary.md
│   ├── export-workflow-overview.md
│   └── data-quality-and-sources.md
├── skills/
│   ├── textile-export-assistant/
│   │   ├── SKILL.md
│   │   ├── knowledge/
│   │   ├── workflows/
│   │   ├── templates/
│   │   ├── examples/
│   │   └── tests/
│   └── [nine further skill directories]
├── scripts/
│   └── validate_repository.py
└── tests/
    └── test_repository.py
```

## Quick start

1. Read `standards/skill-authoring-standard.md`.
2. Open the selected skill's `SKILL.md`.
3. Load only the relevant knowledge and workflow files.
4. Collect missing inputs before calculating or drafting.
5. Produce the output using the skill's templates.
6. Run the repository tests before publishing.

Run validation:

```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

## Textile Export Assistant coverage

Includes product-family intake for terry towels/bathrobes, bed linen, garments, fabrics and yarn; Pakistan PSW and bank coordination notes; export lifecycle and product-specific workflows; readiness/specification/shipment templates; and behavioural evaluation prompts. It does not provide definitive legal, customs, tax, tariff, HS-code or destination-market determinations.

## Platform use

The core skill instructions are platform-neutral Markdown. For each platform, paste or attach the `SKILL.md` and relevant supporting files using that platform's supported custom-instruction, project-knowledge, or agent-skill mechanism. Platform feature availability and file-loading limits vary; this repository does not imply that one-click installation is available on all three platforms.

## Important operating boundary

The skills provide workflow assistance and draft business outputs. They must not invent buyer details, prices, shipment status, regulations, HS classifications, certificates, customs requirements, or legal conclusions. Verify current requirements with the relevant official authority, bank, carrier, buyer, or qualified professional before acting.

## Versioning

Use semantic versioning:
- MAJOR: incompatible instruction or output changes.
- MINOR: new workflows, templates, or capabilities.
- PATCH: corrections and clarifications.

See `CHANGELOG.md` in future releases for a record of changes.
