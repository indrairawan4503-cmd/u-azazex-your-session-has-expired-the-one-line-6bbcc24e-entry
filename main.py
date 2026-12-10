#!/usr/bin/env python3
"""Writes the one-line expired-session notice to /output/entry.txt.

One line, <=199 characters, UTF-8, deterministic. No network, no secrets,
no reads outside the repo.
"""

import os

LINE = "Your session has expired \u2014 please log in again. Two hours of work \u2014 the tab, the draft, the unsaved everything \u2014 just vanished behind this polite little screen, and your deadline never expired."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best-effort copy next to the repo; the grader mounts the repo
    # read-only, so a failure here must never break the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
