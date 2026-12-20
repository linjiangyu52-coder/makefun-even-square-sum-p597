"""Even-square sum: exact sum of squares of the even integers on a line.

Input layout (make.fun grader): exactly one ``<id>.in`` file sits in
/input holding one line of space-separated decimal integers, and the
answer belongs in /output/<id>.out as one decimal line.

Bounds that shape the implementation:
  * up to 500,000 integers, each up to 1,000 digits, line up to 5 MB;
  * squares and the total need exact big-integer arithmetic (no float,
    no fixed width);
  * odd integers contribute nothing, so their parity is read from the
    final digit and they are never converted at all -- in the all-odd
    and few-even tests that skips almost every conversion;
  * repeated values are common, so each distinct even token's square
    is computed once and cached by its raw bytes (sign included, so
    ``-4`` and ``4`` are separate keys with the same square).
"""

import os
import sys

# Last-digit bytes that make a decimal integer even.
_EVEN_LAST = frozenset(b"02468")


def solve(data: bytes) -> int:
    """Return the sum of squares of the even integers in *data*."""
    total = 0
    squares: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] not in _EVEN_LAST:
            continue  # odd: ignored, never parsed
        square = squares.get(token)
        if square is None:
            value = int(token)
            square = value * value
            squares[token] = square
        total += square
    return total


def _grader_paths() -> tuple[str, str] | None:
    """Locate the grader's input file and matching output path."""
    try:
        names = os.listdir("/input")
    except OSError:
        return None
    inputs = sorted(name for name in names if name.endswith(".in"))
    if not inputs:
        return None
    name = inputs[0]
    return os.path.join("/input", name), os.path.join("/output", name[:-3] + ".out")


def main() -> None:
    paths = _grader_paths()
    if paths is None:
        # Plain-terminal fallback: read the line from stdin, print the sum.
        sys.stdout.write(f"{solve(sys.stdin.buffer.read())}\n")
        return
    in_path, out_path = paths
    with open(in_path, "rb") as handle:
        answer = solve(handle.read())
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="ascii", newline="\n") as handle:
        handle.write(f"{answer}\n")


if __name__ == "__main__":
    main()
