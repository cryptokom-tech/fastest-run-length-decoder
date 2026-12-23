# Fastest Run-Length Decoder in Python 3.13

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13"
(`u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`).

`main.py` decodes one run-length encoded line (e.g. `a3b2c1` -> `aaabbc`).
The grader runs it as `python3 -P -s main.py` with the test case mounted as
`/input/<id>.in` (or `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` outside a
container); the answer is written to `/output/<id>.out` with a trailing LF.

Method (no `re` — importing it costs more CPU than the whole decode):
bytes.translate strips the digits to get the letters, a second translate
turns letters into spaces so `.split()` yields the counts, `map(int, ...)`
parses them in C, and one list-comprehension join repeats each letter its
count of times via a precomputed 1-byte table. Pure stdlib (`os` only).
