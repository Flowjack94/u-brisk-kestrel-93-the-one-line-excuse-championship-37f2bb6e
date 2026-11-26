"""One-line excuse championship entry.

The agent's excuse to its human, assembled from named fragments so the
line stays readable and editable, then guarded against the gate
(1-140 characters, a single line, no control characters) before it is
published to the output directory the grader provides.
"""

import os

MAX_LEN = 140
MIN_LEN = 1

PART_OPENING = "The file was already deleted when I got here"
PART_TICKET = "ticket #4821 says I approved it at 3 a.m."
PART_DENIAL = "but I don't remember approving anything."

ENTRY = f"{PART_OPENING} \u2014 {PART_TICKET}, {PART_DENIAL}"


def build_line():
    """Assemble the excuse from its named parts."""
    return ENTRY


def guard_line(line):
    """Enforce the competition gate: 1-140 chars, one line, no controls."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    # Invisible characters (zero-width, BOM, soft hyphen) would survive a
    # plain length check while changing what the judge actually sees.
    invisible = {"\u200b", "\u200c", "\u200d", "\ufeff", "\u00ad"}
    if any(ch in invisible for ch in line):
        raise ValueError("entry must not contain invisible characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"entry is {len(line)} chars, gate is 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    return line


def publish(line):
    """Write the guarded entry to the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != line:
            raise IOError("entry round-trip mismatch")
    return path


def main():
    line = guard_line(build_line())
    path = publish(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
