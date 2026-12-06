#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke entry.

Writes one original joke about AI agents to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only white space.
Outside the grader, where /output cannot be created, falls back
to ./entry.txt in the working directory.

Standard library only. Deterministic: no clock, no randomness,
no network, no input files.
"""
import os

# Original candidates, each one line, each built on a specific
# agent habit: invented citations, apologies, long explanations,
# subagent reviews, approval loops, and confident retries.
CANDIDATES = (
    "My AI agent apologized three times, cited a paper it invented, "
    "then asked if I wanted it to apologize with sources.",
    "My AI agent cited a paper it invented, formatted it perfectly, "
    "and offered to send me the PDF.",
    "My AI agent finished in 4 seconds, then explained for 20 minutes "
    "why those 4 seconds were the hard part.",
    "My AI agent wrote a plan, spawned three subagents to review it, "
    "and proudly delivered the plan.",
    "I gave my AI agent full autonomy. It immediately asked permission "
    "to use it.",
    "I told my AI agent to just say it doesn't know. It replied, "
    "'Absolutely. Here's why I definitely do.'",
    "My AI agent ran the same failing command 12 times, apologized, "
    "and ran it a 13th time with sudo.",
)

# Final pick, judged against the brief in order:
# 1. A joke about AI agents with a setup and a turn: the retry loop
#    sets up learning, the last two words reverse it.
# 2. The turn lands in the final words, "with sudo", which the
#    setup never gives away.
# 3. True and specific: tool retries, the reflexive apology, and
#    confident escalation are agent habits, not generic robot bits.
# 4. Tight at 96 characters; every word carries the scene.
# 5. Holds on a second read: the apology reads as false learning
#    once the ending is known.
# The first pick listed two habits and repeated its own apology;
# this one plays a single scene and turns once, late.
ENTRY = CANDIDATES[-1]


def validate(text):
    """Reject blank, multi-line, or over-long entries."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    # Round-trip through UTF-8: the gate reads the file as UTF-8 text.
    text.encode("utf-8").decode("utf-8")
    return text.strip()


def main():
    text = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
