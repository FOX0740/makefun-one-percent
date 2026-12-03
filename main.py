"""The One Percent Excuse — make.fun entry.

Writes one original one-line excuse, spoken by a laptop dying at one
percent battery, to /output/entry.txt. The gate requires UTF-8 text of
1-200 characters, exactly one line, not only whitespace.
"""

import os

LINE = "I'm not dying \u2014 I'm just finally taking the nap you keep scheduling for yourself."


def main():
    # The grader runs the program with /output mounted; allow an
    # override for local testing.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Gate check before writing: 1-200 chars, exactly one line.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and confirm exactly what was written, so a failed or
    # partial write cannot pass silently.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("verification failed: entry.txt does not match")


if __name__ == "__main__":
    main()
