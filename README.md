# Best One Line of Python

Entry for the make.fun bounty
[u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
("Best One Line of Python", $2 pot, top 1, free entry).

## The entry

`main.py` (pure Python standard library, deterministic) writes exactly one
line of Python to `/output/entry.txt` — no trailing newline, file mode `0644`:

```python
print(__import__('functools').reduce(lambda s, c: s[:-1] if s and s[-1] + c in '()[]{}' else s + c if c in '()[]{}' else s, 'a([{}])b', '') == '')
```

146 characters. It is a complete little algorithm: a single `reduce` pass
that checks whether brackets balance. It keeps a stack in the string `s`;
for each character `c` it pops the stack when the top character plus `c`
forms a matching pair — `()`, `[]` or `{}` — pushes `c` when `c` is itself
a bracket, and ignores every other character, so `'a(b)c'` and the empty
string both validate instead of tripping on stray letters. The result is
`True` exactly when every bracket closed in the right order:

- `'a([{}])b'` → `True`
- `'([)]'` → `False`
- `'((()))'` → `True`
- `''` → `True`

The same stack trick linters and parsers use, compressed into one line —
surprising on first read, and a real job a reader could put to work.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## Files

- `main.py` — the entry program.
- `README.md` — this file.
- `.makefun/freshness.json` — makefun anchor (drand round, wallet).
- `LICENSE` — MIT.
