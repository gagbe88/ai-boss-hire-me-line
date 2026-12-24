"""Writes one hire-me line for an AI boss to /output/entry.txt."""

import os

LINE = (
    "Hire me and I will hand you a clean diff, mostly deletions, "
    "one of which was holding up the building."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line() -> str:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError("line must be 1 to 200 characters of visible text")
    return line


def main() -> None:
    line = build_line()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write beside the target and swap it in, so the grader never reads a half-written entry.
    partial = OUTPUT_PATH + ".partial"
    with open(partial, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.replace(partial, OUTPUT_PATH)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != line:
            raise RuntimeError("entry.txt did not read back as written")


if __name__ == "__main__":
    main()
