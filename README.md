# Meeting Note Summarizer

[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors)](https://github.com/sponsors/sdotwinter)

A lightweight Python CLI that summarizes meeting transcripts and extracts action items and decisions.

## What it does
- Generates a concise executive summary
- Extracts likely action items (owner/task/due date when present)
- Extracts decisions from meeting text
- Supports `.txt`, `.md`, and `.json` transcript formats

## Usage
```bash
cd /home/sean/.openclaw/workspace/app-factory-hub/projects/meeting-note-summarizer
python3 main.py summarize sample.txt
python3 main.py actions sample.txt --output json
python3 main.py decisions sample.txt --out decisions.md
```

## Files
- `main.py` - entry point
- `cli.py` - command-line interface
- `summarizer.py` - summarization + extraction logic
- `io_utils.py` - file input/output helpers
- `config.py` - config placeholder
- `requirements.txt` - dependencies

## Sponsorware
This project is released as **Sponsorware**.

- Free for personal evaluation and non-commercial use.
- Commercial/team usage and premium templates require sponsorship.
- Suggested sponsorship: **$14/month**.
