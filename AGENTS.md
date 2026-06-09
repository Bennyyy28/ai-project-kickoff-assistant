# Repository Instructions

## Project Scope

AI Project Kickoff Assistant is a local-only Python CLI portfolio project. It converts a messy project idea into a structured Markdown kickoff packet.

## Guardrails

- Keep the project standard-library only.
- Do not add API calls, databases, logins, web apps, or external integrations.
- Keep the CLI easy to run and explain.
- Keep generated output deterministic unless a task explicitly asks otherwise.
- Do not write outside this repository.

## Git Workflow

- Check `git status` before editing.
- Keep commits focused.
- Do not push unless explicitly asked.

## Validation

Run project validation before claiming success:

```bash
python3 kickoff.py --idea "Build an AI tool that helps students summarize lectures and create study plans."
test -f outputs/project-kickoff.md
python3 -m py_compile kickoff.py
git status --short
```
