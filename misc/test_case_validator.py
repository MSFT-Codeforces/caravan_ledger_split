
import sys
import re

DIGITS_RE = re.compile(r"^[0-9]+$")

def is_uint_token(tok: str) -> bool:
    return bool(DIGITS_RE.match(tok))

def invalid():
    print("False")
    sys.exit(0)

def main():
    data = sys.stdin.read()
    if data == "":
        invalid()

    # Normalize Windows/Mac line endings to avoid false negatives on CRLF/CR inputs
    data = data.replace("\r\n", "\n").replace("\r", "\n")

    lines = data.splitlines()

    # Disallow empty lines (strict line-based format)
    if any(line == "" for line in lines):
        invalid()

    # First line: exactly one unsigned integer token, no leading/trailing spaces
    first = lines[0]
    if first != first.strip():
        invalid()
    if " " in first:
        # no spaces allowed on t-line (strict)
        invalid()
    if not is_uint_token(first):
        invalid()

    try:
        t = int(first)
    except Exception:
        invalid()

    if not (1 <= t <= 10_000):
        invalid()

    # Must have exactly t test-case lines following
    if len(lines) != 1 + t:
        invalid()

    for idx in range(1, 1 + t):
        line = lines[idx]
        if line != line.strip():
            invalid()

        # Strict spacing: tokens separated by single spaces, no multiple spaces/tabs
        parts = line.split(" ")
        if len(parts) != 3:
            invalid()
        if any(p == "" for p in parts):
            invalid()
        if not all(is_uint_token(p) for p in parts):
            invalid()

        try:
            n = int(parts[0])
            k = int(parts[1])
            d = int(parts[2])
        except Exception:
            invalid()

        # Constraints
        if not (2 <= n <= 10**18):
            invalid()
        if not (1 <= k <= 10**18):
            invalid()
        if not (1 <= d <= 10**18):
            invalid()

        # Structural property: split index i exists with 1 <= i <= n-1, ensured by n>=2.

    print("True")

if __name__ == "__main__":
    main()
