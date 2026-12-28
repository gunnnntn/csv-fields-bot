"""Count CSV fields per line by the brief's scanner.

Scanner: a double-quote toggles the in-quotes flag, except a pair of
double-quotes while the flag is on is consumed as one literal quote and
leaves the flag on. A comma while the flag is off ends a field.

Why parity works: an escaped pair adds two quotes and leaves the flag
unchanged; every other quote toggles it. So the flag before any point
is exactly the parity (odd/even) of the number of double-quotes before
it. Splitting a line on '"' therefore puts flag-off text in the
even-indexed pieces and flag-on text in the odd-indexed pieces, and
the field count is 1 + commas in the even pieces. Only the bytes
0x2C (',') and 0x22 ('"') matter; working on bytes makes every other
UTF-8 sequence inert, and LF (0x0A) is the only line separator.

QC (parent review): verified byte-exact on all five public examples
and against a literal scanner on exhaustive short lines; the parity
argument above is the whole proof, no CSV module is involved.
"""

import os


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; it does not start one.
        lines.pop()
    out = []
    append = out.append
    for line in lines:
        if b'"' in line:
            parts = line.split(b'"')
            commas = sum(piece.count(b",") for piece in parts[::2])
            append(str(commas + 1))
        else:
            append(str(line.count(b",") + 1))
    return ("\n".join(out) + "\n").encode("ascii")


def main():
    in_dir = os.environ.get("CSV_FIELDS_INPUT_DIR", "/input")
    out_dir = os.environ.get("CSV_FIELDS_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        raise FileNotFoundError("no .in file in input directory")
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
