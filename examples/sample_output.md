# Project Kickoff Packet: AI Students Summarize Lectures

## Objective

Turn the idea into a small, useful v1 that can be run locally and explained clearly.

Original idea: Build an AI tool that helps students summarize lectures and create study plans.

## Target User

Students

## Problem

Students may have a real workflow need, but the raw idea needs sharper scope before implementation.

## MVP Scope

- Accept a plain-language idea for AI Students Summarize Lectures.
- Generate a structured Markdown kickoff packet.
- Keep the experience local, deterministic, and easy to validate.

## Out of Scope

- API calls or external AI services
- User accounts or authentication
- Database persistence
- Web application UI
- Complex multi-agent orchestration

## Recommended Repo Structure

```text
.
|-- README.md
|-- kickoff.py
|-- prompts/
|   `-- kickoff_template.md
|-- examples/
|   |-- sample_idea.txt
|   `-- sample_output.md
`-- outputs/
    `-- project-kickoff.md
```

## First Milestone

Ship a command-line prototype that generates a complete kickoff packet for: Build an AI tool that helps students summarize lectures and create study plans.

## Validation Criteria

- `python3 kickoff.py --idea "..."` completes without errors.
- `outputs/project-kickoff.md` is created.
- The output includes every required kickoff section.
- `python3 -m py_compile kickoff.py` passes.

## Codex Implementation Prompt

Implement the scoped v1 locally using Python standard library only. Keep the code small, deterministic, and validated with the documented CLI and compile checks.
