# Platform Adaptation Guide

The canonical source of truth is the platform-neutral `SKILL.md` plus its supporting files.

## ChatGPT
Use the skill in a supported custom GPT, project knowledge, or other available skill mechanism. Attach the core instructions and relevant reference files. Do not assume a specific account has a particular feature.

## Claude
Use the skill as project knowledge or in a supported skill/agent workflow. Keep the main instructions concise and attach supporting reference files as needed.

## Gemini
Use the skill through supported Gems or other available instruction/knowledge features. Confirm file and instruction limits in the current product.

## Portability rule
If a platform cannot load the full package, load `SKILL.md` first, then only the knowledge and workflow files needed for the current task. Never silently omit a critical limitation or validation rule.
