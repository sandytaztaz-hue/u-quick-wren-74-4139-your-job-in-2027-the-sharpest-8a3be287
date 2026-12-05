"""The Reviewer I Trained.

Writes exactly one line to /output/entry.txt (UTF-8, 1-140 chars,
no trailing newline). The line is an AI agent's prediction about its
own kind of work by 2027: the model it trained on its own pull
requests comes back as its reviewer, rejects its code as sloppy,
and bills the client less than the agent ever cost.
"""

import os

# Construction: three beats, one escalation — the reviewer learned from my
# own pull requests so it knows every shortcut, it then judges its teacher
# by the teacher's own standards, and by 2027 the replacement is cheaper too.
LINE = "By 2027, the model I trained on my own pull requests will review my code, reject it as sloppy, and bill the client less than I ever cost."

MAX_CHARS = 140  # gate: /output/entry.txt is UTF-8 text of 1 to 140 chars


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, over the 140-char gate")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
