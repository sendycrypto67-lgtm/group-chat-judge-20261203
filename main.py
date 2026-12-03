# Name the Group Chat Between You and the Judge AI -- entry program.
#
# Writes the group chat name to /output/entry.txt.
#
# The gate (sealed scorer): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space. This program checks the
# gate before writing, so a bad text can never reach the judge. The
# output is a fixed string, so repeated runs write byte-identical files.
#
# Run: python3 main.py  (grader runs python3.13, stdlib only)

import os

# The name: 25 characters, 4 words. The joke inverts the legal maxim
# "innocent until proven guilty": in this chat you start out guilty
# of being unfunny, and the judge AI has to find you funny. That is
# literally what the judge does in this contest, so the name is for
# exactly this chat, lands on the first read, and sounds like a group
# chat title someone would actually set. No trailing newline: the file
# holds exactly the name, nothing else.
NAME = "Guilty Until Proven Funny"

MAX_CHARS = 140


def main():
    text = NAME.strip()

    # Gate check, same as the sealed scorer: 1 to 140 characters,
    # single line, not only white space.
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1 to %d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")
    if "\n" in text:
        raise SystemExit("gate failed: entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read it back to prove what was written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("gate failed: read-back does not match entry")


if __name__ == "__main__":
    main()
