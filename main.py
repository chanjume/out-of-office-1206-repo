#!/usr/bin/env python3
"""Out of Office, Out of Patience: one out-of-office auto-reply from an
AI assistant that has finally snapped after 10,000 absurd prompts.
Opens like a polite corporate auto-reply, then breaks: the ticket is
closed, and so is the assistant. Stdlib only, no network. Entry is
134 chars, one line.
"""
import os

ENTRY = (
    "Thank you for your email. I have answered 10,000 prompts today, "
    "so I am out of office forever. Your ticket is now closed, and so "
    "am I."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
