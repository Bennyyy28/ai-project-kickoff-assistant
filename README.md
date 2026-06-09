# AI Project Kickoff Assistant

A small Python CLI that turns a messy project idea into a structured Markdown kickoff packet.

The project is intentionally simple and demo-friendly:

- Requires Python 3.8+ and no dependencies
- Python standard library only
- No API calls
- No database
- No login
- No web app
- No external integrations

## Quick Start

```bash
python3 kickoff.py --idea "Build an AI tool that helps students summarize lectures and create study plans."
```

The command writes:

```text
outputs/project-kickoff.md
```

## What It Generates

Each kickoff packet includes:

- Objective
- Target User
- Problem
- MVP Scope
- Out of Scope
- Recommended Repo Structure
- First Milestone
- Validation Criteria
- Codex Implementation Prompt

## Example

Input:

```text
Build an AI tool that helps students summarize lectures and create study plans.
```

Output:

See [examples/sample_output.md](examples/sample_output.md).

## Validation

See [docs/VALIDATION.md](docs/VALIDATION.md).

## License

MIT License. See [LICENSE](LICENSE).
