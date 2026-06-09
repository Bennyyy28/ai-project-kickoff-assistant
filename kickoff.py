#!/usr/bin/env python3
"""Generate a Markdown kickoff packet from a messy project idea."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "outputs" / "project-kickoff.md"
TEMPLATE_PATH = ROOT / "prompts" / "kickoff_template.md"


def clean_text(value: str) -> str:
    """Normalize whitespace while preserving the user's wording."""
    return re.sub(r"\s+", " ", value).strip()


def infer_target_user(idea: str) -> str:
    lowered = idea.lower()
    user_patterns = [
        (r"\bstudents?\b", "Students"),
        (r"\bteachers?\b|\beducators?\b|\bprofessors?\b", "Educators"),
        (r"\bdevelopers?\b|\bengineers?\b", "Developers"),
        (r"\bfounders?\b|\bstartups?\b", "Startup founders"),
        (r"\bproject managers?\b|\bpms?\b", "Project managers"),
        (r"\bwriters?\b|\bcreators?\b", "Content creators"),
        (r"\bsmall businesses?\b", "Small business owners"),
    ]

    for pattern, label in user_patterns:
        if re.search(pattern, lowered):
            return label

    return "People who need a focused tool for this workflow"


def infer_project_name(idea: str) -> str:
    words = re.findall(r"[A-Za-z0-9]+", idea)
    stop_words = {
        "a",
        "an",
        "and",
        "app",
        "build",
        "create",
        "for",
        "helps",
        "that",
        "the",
        "to",
        "tool",
        "with",
    }
    keywords = [word for word in words if word.lower() not in stop_words]
    selected = keywords[:4] or ["Project", "Kickoff"]
    return " ".join("AI" if word.lower() == "ai" else word.capitalize() for word in selected)


def build_packet_fields(idea: str) -> dict[str, str]:
    idea = clean_text(idea)
    project_name = infer_project_name(idea)
    target_user = infer_target_user(idea)

    return {
        "project_name": project_name,
        "idea": idea,
        "objective": "Turn the idea into a small, useful v1 that can be run locally and explained clearly.",
        "target_user": target_user,
        "problem": f"{target_user} may have a real workflow need, but the raw idea needs sharper scope before implementation.",
        "mvp_scope": "\n".join(
            [
                f"- Accept a plain-language idea for {project_name}.",
                "- Generate a structured Markdown kickoff packet.",
                "- Keep the experience local, deterministic, and easy to validate.",
            ]
        ),
        "out_of_scope": "\n".join(
            [
                "- API calls or external AI services",
                "- User accounts or authentication",
                "- Database persistence",
                "- Web application UI",
                "- Complex multi-agent orchestration",
            ]
        ),
        "repo_structure": "\n".join(
            [
                "```text",
                ".",
                "|-- README.md",
                "|-- kickoff.py",
                "|-- prompts/",
                "|   `-- kickoff_template.md",
                "|-- examples/",
                "|   |-- sample_idea.txt",
                "|   `-- sample_output.md",
                "`-- outputs/",
                "    `-- project-kickoff.md",
                "```",
            ]
        ),
        "first_milestone": f"Ship a command-line prototype that generates a complete kickoff packet for: {idea}",
        "validation_criteria": "\n".join(
            [
                "- `python3 kickoff.py --idea \"...\"` completes without errors.",
                "- `outputs/project-kickoff.md` is created.",
                "- The output includes every required kickoff section.",
                "- `python3 -m py_compile kickoff.py` passes.",
            ]
        ),
        "codex_prompt": (
            "Implement the scoped v1 locally using Python standard library only. "
            "Keep the code small, deterministic, and validated with the documented CLI and compile checks."
        ),
    }


def render_packet(idea: str) -> str:
    template = Template(TEMPLATE_PATH.read_text(encoding="utf-8"))
    return template.safe_substitute(build_packet_fields(idea)).rstrip() + "\n"


def write_packet(idea: str, output_path: Path = DEFAULT_OUTPUT) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_packet(idea), encoding="utf-8")
    return output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a Markdown project kickoff packet from a messy idea."
    )
    parser.add_argument(
        "--idea",
        required=True,
        help="Messy project idea to turn into a kickoff packet.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    idea = clean_text(args.idea)
    if not idea:
        raise SystemExit("--idea must not be empty")

    output_path = write_packet(idea)
    print(f"Wrote {output_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
