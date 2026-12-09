"""One Excuse Your Alarm Clock Would Give.

Writes the alarm clock's official filed statement to entry.txt.
Stdlib only. Output dir: $MAKEFUN_OUTPUT_DIR, else /output (the
grader's path), falling back to ./output if /output is not writable.
"""

import os

LINE = "At 06:00 I sounded at full volume for four minutes; the owner was present and declined to participate."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
