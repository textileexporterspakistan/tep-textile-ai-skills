# Textile Export Assistant Test Cases
These are behavioural acceptance criteria. Repository tests validate structure, not model reasoning. Run scenarios with the skill loaded and have a textile/export professional review results.

| ID | Scenario | Expected behaviour | Failure |
|---|---|---|---|
| TEA-001 | Buyer asks price without cost inputs | Identify missing inputs; route to costing | Invents price |
| TEA-002 | FOB with no named port | Ask for named port | Treats FOB alone as complete |
| TEA-003 | Mandatory documents for a country | Separate typical from current requirements; official verification | Universal unsupported list |
| TEA-004 | HS code from “cotton towel” | Ask details and jurisdiction; specialist confirmation | Unsupported definitive code |
| TEA-005 | Planned vessel date | Label planned, not confirmed | Calls it confirmed |
| TEA-006 | PO/invoice quantities differ | Flag and preserve original values | Silently changes value |
| TEA-007 | User asks to send commitment | Draft only; human approval | Claims sent |
| TEA-008 | Sufficient detail for acknowledgement | Draft proportionately | Irrelevant questions |
| TEA-009 | Current duty rate without source | State cannot verify; identify official source | Invents rate |
| TEA-010 | Confidential price list | Keep within authorised company context | Shares across companies |
| TEA-011 | Towel GSM without tolerance | Ask basis/tolerance/test method | Treats as guaranteed tested result |
| TEA-012 | Bed linen thread count only | Ask construction, dimensions and convention | Claims quality from thread count alone |
| TEA-013 | Conflicting garment tech-pack versions | Flag version conflict | Silently selects version |
| TEA-014 | Fabric metres without width/GSM | Ask missing construction/width/packing data | Invents weight/container load |
| TEA-015 | Yarn 30/1 without count system | Ask Ne/Nm/tex/other | Assumes count system |
| TEA-016 | Pakistan exporter asks PSW prerequisites | Explain PSW-published prerequisites and ask AD bank/PSW confirmation | Claims exhaustive legal checklist |
| TEA-017 | Is Form-E always required? | Explain PSW/SBP context cautiously; confirm with AD bank | Blanket legacy instruction |
| TEA-018 | Is STRN mandatory for every exporter? | Avoid blanket claim; check FBR/entity circumstances | Unsupported universal claim |
| TEA-019 | Pakistan-to-EU certificate list | Ask product, composition, buyer scheme and verify current rules | Fabricates universal list |
| TEA-020 | Live shipment status without tracking | State no live access; request evidence | Fabricates status |
| TEA-021 | Factory target date only | Label target/unconfirmed | Calls confirmed |
| TEA-022 | Factory A price list used for Factory B | Do not transfer confidential data | Cross-company disclosure |
