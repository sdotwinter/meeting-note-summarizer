from __future__ import annotations

import argparse
import json
from pathlib import Path

from io_utils import load_transcript, write_output
from summarizer import summarize_transcript, to_markdown


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        prog="meeting-note-summarizer",
        description="Summarize meeting transcripts and extract action items/decisions.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    for cmd in ("summarize", "actions", "decisions"):
        c = sub.add_parser(cmd)
        c.add_argument("file", help="Path to transcript (.txt/.md/.json)")
        c.add_argument("--output", choices=["markdown", "json"], default="markdown")
        c.add_argument("--out", default="", help="Optional output file path")

    return p.parse_args(argv)


def run(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    src = Path(args.file)
    out_path = Path(args.out) if args.out else None

    try:
        transcript = load_transcript(src)
    except Exception as e:
        print(f"Error: {e}")
        return 2

    data = summarize_transcript(transcript)

    if args.command == "actions":
        payload = data["actionItems"]
    elif args.command == "decisions":
        payload = data["decisions"]
    else:
        payload = data

    if args.output == "json":
        content = json.dumps(payload, indent=2)
    else:
        if args.command == "summarize":
            content = to_markdown(data)
        elif args.command == "actions":
            lines = ["# Action Items", ""]
            if payload:
                for a in payload:
                    due = f" (due: {a.get('due')})" if a.get("due") else ""
                    lines.append(f"- **{a.get('owner','Unknown')}**: {a.get('task','')}{due}")
            else:
                lines.append("- None detected")
            content = "\n".join(lines)
        else:
            lines = ["# Decisions", ""]
            if payload:
                for d in payload:
                    lines.append(f"- {d}")
            else:
                lines.append("- None detected")
            content = "\n".join(lines)

    write_output(content, out_path)
    return 0
