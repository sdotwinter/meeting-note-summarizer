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

## Sponsorship

This project follows the App Factory sponsorship model:

### $5/month - Supporter
- Sponsor badge on your GitHub profile
- Monthly sponsor update

### $25/month - Builder Circle
- Everything in Supporter
- Name listed in project Sponsors section (monthly refresh)
- Access to private sponsor Discord channel

### $100/month - Priority Maintainer
- Everything in Builder Circle
- Priority bug triage for your reports (max 2 issues/month)
- Response target: within 5 business days

### $1,000/month - Operator Advisory
- Everything in Priority Maintainer
- Dedicated async advisory support
- Service boundary: guidance and review only (no custom development included)

### $5,000 one-time - Custom Project Engagement
- Custom contract engagement
- Discovery required before kickoff
- Scope, timeline, and deliverables agreed in writing

Sponsor: https://github.com/sponsors/sdotwinter

