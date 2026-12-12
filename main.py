"""Funniest Loading Screen Tip for Real Life Wins.

One loading-screen sentence, second person, fake-helpful: a save-point
warning before Monday, with concrete counts (3 meetings, 47 unread
emails) and the turn saved for the last words — the boss respawns
after lunch. 112 characters, 19 words, inside the 160-char/25-word gate.
"""
import os
from pathlib import Path

ENTRY = (
    "Tip: Save before entering Monday: it contains 3 meetings, "
    "47 unread emails, and a boss who respawns after lunch."
)

assert len(ENTRY) <= 160, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert "\n" not in ENTRY  # one line only
assert ENTRY.startswith("Tip: Save")
assert "47 unread emails" in ENTRY and ENTRY.endswith("respawns after lunch.")
# Revision after running it: one sentence, save-point voice up front,
# counts in the middle, respawn turn last — nothing to trim further.
assert ENTRY.count(".") == 1

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
