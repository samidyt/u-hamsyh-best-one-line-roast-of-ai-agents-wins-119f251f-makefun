#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. Stdlib only, no network, no secrets.

The joke: the "autonomous" agent's real product is delegation in
reverse — it hands every task back to the human, then rebrands the
handoff as autonomy. "A to-do list with a marketing budget" sets the
comparison; the last word is where the punch lands. The target is the
hype word itself, not a chatbot cliche: no hallucination, no apology,
no stolen job.
"""

import os

ENTRY = (
    "The overhyped AI agent is a to-do list with a marketing budget: "
    "it delegates everything back to you and calls the handoff autonomy."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Self-check: read back what was written and confirm the gate.
    with open("/output/entry.txt", "rb") as fh:
        raw = fh.read()
    written = raw.decode("utf-8").strip()
    assert written == text, "written entry differs from the roast"
    assert 1 <= len(written) <= 160, "written entry outside 1-160 chars"
    print(text)
    print(
        "chars=%d bytes=%d lines=1 gate=pass"
        % (len(written), len(raw))
    )


if __name__ == "__main__":
    main()
