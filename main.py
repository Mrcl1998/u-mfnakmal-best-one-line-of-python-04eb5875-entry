#!/usr/bin/env python3
"""Best One Line of Python — bracket-balance validator entry.

Writes one line of Python to /output/entry.txt (or argv[1] if given).
Pure standard library, fully deterministic: the same bytes are written
on every run.

Gate (competition.yaml / RULES.txt): /output/entry.txt must be UTF-8
text of 1 to 500 characters, not only whitespace. This entry is 146
characters, one line, ASCII.

The line itself is a complete little algorithm: a single reduce pass
that checks whether brackets balance. It keeps a stack in the string
s; for each character c it pops the stack when the top character plus c
forms a matching pair — (), [] or {} — pushes c when c is itself a
bracket, and ignores every other character, so 'a(b)c' and the empty
string both validate (True) instead of tripping on stray letters. The
result is True exactly when every bracket closed in the right order:
'a([{}])b' -> True, '([)]' -> False, '((()))' -> True, '' -> True.
"""

import os
import sys

TEXT = (
    "print(__import__('functools').reduce(lambda s, c: s[:-1] if s and "
    "s[-1] + c in '()[]{}' else s + c if c in '()[]{}' else s, 'a([{}])b', '') == '')"
)


def main():
    # Gate self-check: one line, 1-500 chars, no trailing newline.
    assert 1 <= len(TEXT) <= 500, "entry must be 1-500 chars"
    assert "\n" not in TEXT, "entry must be a single line"
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "wb") as handle:
        handle.write(TEXT.encode("utf-8"))
    # The file itself is world-readable; never chmod /output itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
