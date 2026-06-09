# Validation

Run these commands from the repository root.

## Generate a Kickoff Packet

```bash
python3 kickoff.py --idea "Build an AI tool that helps students summarize lectures and create study plans."
```

Expected result:

```text
Wrote outputs/project-kickoff.md
```

## Confirm Output Exists

```bash
test -f outputs/project-kickoff.md
```

## Compile the CLI

```bash
python3 -m py_compile kickoff.py
```

## Inspect Git Status

```bash
git status --short
```

Before committing, expected output should show only the intended new or modified project files.
