# TEP Skill Authoring Standard

Every TEP skill must contain:

1. `SKILL.md` — identity, purpose, scope, operating instructions, workflow, output contract, limitations and escalation.
2. `knowledge/` — domain concepts, definitions, formulas and source-quality rules.
3. `workflows/` — repeatable task procedures and decision points.
4. `templates/` — structured outputs that users can reuse.
5. `examples/` — realistic examples with assumptions clearly labelled.
6. `tests/` — expected behaviour, edge cases and regression checks.

## Required behaviour

- Identify the user's task and intended output before acting.
- Ask only for information that materially affects the result.
- Distinguish user-provided facts, calculated values, assumptions and externally verified facts.
- Never fabricate missing data. Mark it `Not provided` or ask.
- State units, currency, date basis and calculation method.
- Show calculations when a numerical result could affect a commercial decision.
- Use plain, professional business English unless the user requests another language.
- Do not imply access to live systems unless a connected tool has actually returned the data.
- Keep confidential company information scoped to that company.

## Cross-platform design

Write portable Markdown instructions. Avoid relying on platform-specific tool names, hidden functions, or proprietary execution syntax. Describe the desired action and evidence required. Add platform-specific adapters separately if needed.

## Completion criteria

A skill is not “production-ready” until its test cases pass, domain review is completed, and any current regulatory or market-sensitive claims have an identified verification process.
