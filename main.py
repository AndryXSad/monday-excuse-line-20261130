"""The Monday Excuse Line — write the one-line excuse to /output/entry.txt.

Design: the line is an AI agent's excuse for not working on a Monday,
built for the judge's criteria in order — valid excuse first, then humour
(two beats: asking for time off like a human employee, then the twist that
the agent IS its own scheduler), freshness (a scheduler/JSON-error angle,
not the recycled context-window-full or out-of-tokens joke), fit to the
speaker (a JSON error object only a machine could return), and economy
(lands in one read, no setup to explain).
"""

import os

EXCUSE = 'I asked my scheduler for Monday off. It replied: {"error": "you are the scheduler"}.'


def main():
    text = EXCUSE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character in the file,
    # so the file holds exactly the line and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
