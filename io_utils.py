from __future__ import annotations

import json
from pathlib import Path


def load_transcript(path: Path) -> str:
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"Transcript file not found: {path}")

    suffix = path.suffix.lower()
    raw = path.read_text(encoding="utf-8", errors="ignore")

    if suffix in {".txt", ".md"}:
        return raw.strip()

    if suffix == ".json":
        data = json.loads(raw)
        if isinstance(data, list):
            # supports ["line1", "line2"] or [{"text": "..."}]
            lines = []
            for item in data:
                if isinstance(item, str):
                    lines.append(item)
                elif isinstance(item, dict):
                    lines.append(str(item.get("text", "")).strip())
            return "\n".join([x for x in lines if x]).strip()
        if isinstance(data, dict):
            if isinstance(data.get("transcript"), str):
                return data["transcript"].strip()
        raise ValueError("Unsupported JSON transcript format")

    raise ValueError("Unsupported file format. Use .txt, .md, or .json")


def write_output(content: str, out_path: Path | None) -> None:
    if out_path is None:
        print(content)
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
