#!/usr/bin/env python3
"""
fill_application.py — point an agent at your own context and let it draft a YC
event application in your voice.

The live YC form is behind a login, so this doesn't submit anything. It reads a
context file (everything true about you) and a questions file (the reverse-
engineered form), then drafts every free-text answer and stitches the whole
thing into a single markdown file you can read, edit and paste.

Usage:
    export ANTHROPIC_API_KEY=...        # or it reads ~/.claude/.env
    python3 fill_application.py \
        --context context/freddie.md \
        --questions questions.yaml \
        --out examples/yc-paris-startup-school.md

Dependencies: anthropic, pyyaml  (see requirements.txt)
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import yaml
from anthropic import Anthropic

MODEL = os.environ.get("EVENT_MODEL", "claude-sonnet-4-6")

SYSTEM = """You are drafting a real application on behalf of the person described \
in the context. Write in the first person, in their voice. British English. No \
em dashes — use hyphens. Lead with the idea, not with yourself. Concrete over \
abstract: name the product, the customer, the number. Then cut it by a third. \
No marketing fluff, no "I am passionate about". Every claim must be supported by \
the context — never invent facts, numbers, or links. Return only the answer text, \
nothing else."""

PROMPT = """# Context about me

{context}

# The question

{question}

Write my answer in no more than {max_words} words. Return only the answer."""


def load_env_key() -> None:
    """Fall back to ~/.claude/.env if the key isn't already in the environment."""
    if os.environ.get("ANTHROPIC_API_KEY"):
        return
    env = Path.home() / ".claude" / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        if line.startswith("ANTHROPIC_API_KEY="):
            os.environ["ANTHROPIC_API_KEY"] = line.split("=", 1)[1].strip().strip('"')
            return


def draft(client: Anthropic, context: str, q: dict) -> str:
    msg = client.messages.create(
        model=MODEL,
        max_tokens=700,
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": PROMPT.format(
                context=context,
                question=q["prompt"],
                max_words=q.get("max_words", 150),
            ),
        }],
    )
    return "".join(b.text for b in msg.content if b.type == "text").strip()


def render(event: str, facts: dict, drafted: list[tuple[str, str]]) -> str:
    out = [f"# Application — {event}\n", "## Fields\n"]
    for k, v in facts.items():
        out.append(f"- **{k.replace('_', ' ').title()}:** {v}")
    out.append("\n## Answers\n")
    for prompt, answer in drafted:
        out.append(f"### {prompt}\n\n{answer}\n")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--context", default="context/freddie.md")
    ap.add_argument("--questions", default="questions.yaml")
    ap.add_argument("--out", default="examples/output.md")
    args = ap.parse_args()

    load_env_key()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("No ANTHROPIC_API_KEY found (env or ~/.claude/.env).", file=sys.stderr)
        return 1

    context = Path(args.context).read_text()
    spec = yaml.safe_load(Path(args.questions).read_text())

    client = Anthropic()
    drafted: list[tuple[str, str]] = []
    for q in spec.get("questions", []):
        print(f"  drafting: {q['id']} ...", file=sys.stderr)
        drafted.append((q["prompt"].strip(), draft(client, context, q)))

    out = render(spec.get("event", "Application"), spec.get("facts", {}), drafted)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(out)
    print(f"Wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
