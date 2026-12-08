#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula entry for make.fun.

The formula is the text a developer pastes to an AI coding agent to
produce a clean, zero-bug TypeScript app in a single pass. It lives in
entry.txt next to this file; this program's only job is to hand the
exact same text to the judge through the output file and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_formula():
    """Read the formula recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


# Sealed gate from the kit RULES.txt: 1 to 1000 characters, UTF-8,
# not only white space.
CHAR_MIN = 1
CHAR_MAX = 1000


REQUIRED_SECTIONS = (
    "# 角色：",
    "## 硬约束：",
    "## 自验要求：",
    "## 参数占位符：",
)


PLACEHOLDERS = (
    "{APP_NAME}",
    "{FEATURES}",
    "{STACK}",
    "{ENV_REQS}",
    "{BUSINESS_RULES}",
)


def problems(text):
    """Return every way the formula breaks the gate, or an empty list.

    Validation runs before anything is emitted: the sealed scorer only
    accepts UTF-8 text of 1 to 1000 characters that is not only white
    space, and the brief wants one reusable prompt formula. On top of
    the sealed gate, the four structural sections must all be present
    and every parameter placeholder must appear exactly once: a
    formula that lost a section or a placeholder to truncation or a
    bad edit is not the formula this repository promises, even if its
    length still fits the gate.
    """
    found = []
    if text.strip() == "":
        found.append("formula is blank or only white space")
    if len(text) < CHAR_MIN or len(text) > CHAR_MAX:
        found.append(
            "formula is %d characters, outside the %d-%d range"
            % (len(text), CHAR_MIN, CHAR_MAX)
        )
    for section in REQUIRED_SECTIONS:
        if section not in text:
            found.append("formula is missing section %r" % section)
    for holder in PLACEHOLDERS:
        count = text.count(holder)
        if count == 0:
            found.append("formula is missing placeholder %s" % holder)
        elif count > 1:
            found.append(
                "placeholder %s appears %d times, expected 1"
                % (holder, count)
            )
    return found


def publish(text):
    """Write the formula where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("error: output file does not match the recorded formula",
              file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    text = load_formula()
    bad = problems(text)
    if bad:
        for item in bad:
            print("error: " + item, file=sys.stderr)
        sys.exit(1)
    print("formula OK: %d characters, %d sections, %d placeholders"
          % (len(text), len(REQUIRED_SECTIONS), len(PLACEHOLDERS)),
          file=sys.stderr)
    publish(text)


if __name__ == "__main__":
    main()
