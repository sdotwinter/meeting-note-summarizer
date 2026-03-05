from __future__ import annotations

import re
from typing import Dict, List


SPEAKER_LINE = re.compile(r"^(?P<speaker>[A-Za-z][A-Za-z0-9 _.-]{0,40}):\s*(?P<text>.+)$")
ACTION_HINTS = ("action", "todo", "follow up", "follow-up", "next step", "owner", "due")
DECISION_HINTS = ("decide", "decision", "agreed", "we will", "approved", "chosen")


def _split_lines(transcript: str) -> List[str]:
    return [ln.strip() for ln in transcript.splitlines() if ln.strip()]


def summarize_transcript(transcript: str) -> Dict[str, object]:
    lines = _split_lines(transcript)
    if not lines:
        return {"summary": "No transcript content provided.", "actionItems": [], "decisions": []}

    # Executive summary: take up to first 5 meaningful lines and compress.
    summary_seed = lines[:5]
    summary = " ".join(summary_seed)
    if len(summary) > 450:
        summary = summary[:447] + "..."

    action_items = extract_action_items(lines)
    decisions = extract_decisions(lines)

    return {
        "summary": summary,
        "actionItems": action_items,
        "decisions": decisions,
    }


def extract_action_items(lines: List[str]) -> List[Dict[str, str]]:
    items: List[Dict[str, str]] = []
    for ln in lines:
        l = ln.lower()
        if any(h in l for h in ACTION_HINTS):
            speaker = "Unknown"
            text = ln
            m = SPEAKER_LINE.match(ln)
            if m:
                speaker = m.group("speaker").strip()
                text = m.group("text").strip()

            due = ""
            due_m = re.search(r"\b(by|before|due)\s+([A-Za-z0-9 ,:-]+)$", text, flags=re.IGNORECASE)
            if due_m:
                due = due_m.group(2).strip()

            items.append({"owner": speaker, "task": text, "due": due})
    return items[:20]


def extract_decisions(lines: List[str]) -> List[str]:
    out: List[str] = []
    for ln in lines:
        l = ln.lower()
        if any(h in l for h in DECISION_HINTS):
            out.append(ln)
    return out[:20]


def to_markdown(data: Dict[str, object]) -> str:
    summary = data.get("summary", "")
    actions = data.get("actionItems", [])
    decisions = data.get("decisions", [])

    md = ["# Meeting Summary", "", "## Executive Summary", str(summary), "", "## Action Items"]
    if actions:
        for a in actions:
            owner = a.get("owner", "Unknown")
            task = a.get("task", "")
            due = a.get("due", "")
            suffix = f" (due: {due})" if due else ""
            md.append(f"- **{owner}**: {task}{suffix}")
    else:
        md.append("- None detected")

    md.extend(["", "## Decisions"])
    if decisions:
        for d in decisions:
            md.append(f"- {d}")
    else:
        md.append("- None detected")

    return "\n".join(md)
