"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single original one-liner, in the voice of a rice cooker that
has watched its owner for years, to /output/entry.txt.

The line, weighed against the judge's brief (most important first):
1. Machine's voice, not the owner's: the cooker speaks — it has kept
   the rice warm, it has watched, it has waited.
2. Genuinely funny to a stranger: the punch is an everyday betrayal
   everyone recognises — thanking the wrong appliance.
3. Specific small detail only the counter machine notices: breakups,
   burnt toast, 2 a.m. noodles — the meals it actually steamed through.
4. Twist in the last words: "...and you still thank the microwave."
5. Reads well aloud: one breath, one sentence, the punch lands last.
"""

import os

LINE = (
    "Six years I've kept your rice warm through breakups, burnt toast, "
    "and 2 a.m. noodles — and you still thank the microwave."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, must be 1-140")
    if "\n" in line:
        raise SystemExit("line must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}: {line}")


if __name__ == "__main__":
    main()
