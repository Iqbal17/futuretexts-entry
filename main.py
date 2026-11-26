"""Texts From Your Future Self — one-line entry.

Decision record (candidates weighed on humour first, freshness second;
the judge penalises the obvious "still broke / still tired" angles):

1. "Future you: the gym finally paid off. You joined in 2031. The
   treadmill misses you. So do I, sort of." (~104 chars)
   REJECTED: gentle and specific, but the punchline is a shrug, not a
   twist; reads more wistful than funny.

2. "Future you: stop saving the good towels for guests. The guests never
   came. The towels are in therapy now." (~110 chars)
   STRONG RUNNER-UP: specific domestic detail, good escalation, fresh
   angle. Loses to the winner because its last line is a cute image
   rather than a reversal — the joke plateaus instead of landing.

3. "It's you from 2040. We finally learned to cook. The smoke alarm is
   now our dinner bell. Buy batteries. Lots of batteries." (~127 chars)
   REJECTED: likeable voice and a decent callback, but "can't cook" is a
   well-worn self-deprecation lane and the punchline repeats the setup
   instead of flipping it.

4. CHOSEN: "Don't buy the extended warranty. I'm texting you from inside
   the washing machine." (81 chars)
   WINS: opens as mundane consumer advice, then the second sentence
   reverses it — the future self is trapped inside the appliance, so the
   warranty advice is already too late and the narrator is the victim of
   his own tip. Absurd, specific, fast payoff, no wasted words, and a
   genuinely fresh angle (appliance horror, not broke/tired). Reads
   exactly like a panicked text from a future self. At 81 characters it
   also leaves the tie-break (smaller text wins an exact rate tie) firmly
   in our favour versus the longer candidates above.

The program writes exactly the chosen line (plus a trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python stdlib only.
"""

import os


LINE = "Don't buy the extended warranty. I'm texting you from inside the washing machine."


def validate_line(line: str) -> None:
    """Gate check: the entry must be 1-200 chars, a single line, non-blank."""
    assert isinstance(line, str) and line.strip(), "line must be non-blank text"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
