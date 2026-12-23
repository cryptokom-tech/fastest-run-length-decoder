import os

_ONE = [bytes((i,)) for i in range(256)]
_DIGITS = b"0123456789"
_LET2SP = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


def _decode(data):
    if data[-1:] == b"\n":
        data = data[:-1]
    letters = data.translate(None, _DIGITS)
    nums = data.translate(_LET2SP).split()
    one = _ONE
    return b"".join([one[c] * n for c, n in zip(letters, map(int, nums))])


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not in_dir and os.path.isdir("/input"):
        in_dir, out_dir = "/input", "/output"
    if in_dir:
        name = os.listdir(in_dir)[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        out = _decode(data) + b"\n"
        out_dir = out_dir or "/output"
        fd = os.open(os.path.join(out_dir, name[:-3] + ".out"),
                     os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.write(fd, out)
        finally:
            os.close(fd)
    else:
        import sys
        sys.stdout.buffer.write(_decode(sys.stdin.buffer.read()) + b"\n")


main()
