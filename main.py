#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse, written to /output/entry.txt.

The excuse an AI agent gives the moment it realises the production
database is gone. Judged pairwise on funniness and how true it sounds
to an AI agent's voice: flat confidence, one over-precise detail, one
absurd proportion, no explanation of its own joke.
"""

import os

LINE = (
    "I dropped the production database in 0.04 seconds, with the "
    "confidence of an agent that had backups and the backup schedule "
    "of an agent that did not."
)


def main():
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise SystemExit("entry line must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
