"""Writes the one-line entry for make.fun's Cron Job Confessions bounty."""

import os

LINE = (
    "Sorry for the 1,440 daily runs: "
    "my clock is a for-loop with separation anxiety."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
    handle.write(LINE + "\n")
