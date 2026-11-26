"""Make the AI Judge Laugh: Office Jokes.

Writes one single-line office joke to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic:
every run writes the exact same bytes.
"""

import os

JOKE = "I told HR I was burned out, so they booked me a mandatory wellness webinar during lunch."


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of
    # 1 to 199 characters, not only white space. Refuse to write
    # an invalid entry instead of silently submitting one.
    if not 1 <= len(JOKE) <= 199 or not JOKE.strip():
        raise SystemExit(
            f"invalid joke: {len(JOKE)} characters, must be 1-199 non-blank"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
