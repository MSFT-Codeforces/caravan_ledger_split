
import os
import re
from typing import Tuple, List


_INT_RE = re.compile(r"^[+-]?\d+$")
# Strict: exactly 3 integer tokens separated by single spaces, no leading/trailing spaces.
_LINE3_RE = re.compile(r"^[+-]?\d+ [+-]?\d+ [+-]?\d+$")


def _fail(msg: str) -> Tuple[bool, str]:
    return (False, msg)


def _strip_single_trailing_newline(s: str) -> Tuple[bool, str, str]:
    """
    Allow at most one trailing newline at EOF.
    Otherwise strict about whitespace. Disallow CR.
    """
    if "\r" in s:
        return False, "Output contains carriage return (\\r); expected UNIX newlines only", s
    if s.endswith("\n"):
        s2 = s[:-1]
        if s2.endswith("\n"):
            return False, "Output has more than one trailing newline at EOF", s
        return True, "OK", s2
    return True, "OK", s


def _parse_input(input_text: str) -> Tuple[bool, str, int, List[Tuple[int, int, int]]]:
    if "\r" in input_text:
        return False, "Input contains carriage return (\\r); expected UNIX newlines only", 0, []
    toks = input_text.strip().split()
    if not toks:
        return False, "Empty input", 0, []
    try:
        t = int(toks[0])
    except Exception:
        return False, "First token of input is not an integer t", 0, []
    if t < 1:
        return False, f"Invalid input: t={t} < 1", 0, []
    if t > 10_000:
        return False, f"Invalid input: t={t} > 10000", 0, []
    expected = 1 + 3 * t
    if len(toks) != expected:
        return False, f"Invalid input: expected {expected} tokens, got {len(toks)}", 0, []
    cases: List[Tuple[int, int, int]] = []
    idx = 1
    for ci in range(1, t + 1):
        try:
            n = int(toks[idx])
            k = int(toks[idx + 1])
            d = int(toks[idx + 2])
        except Exception:
            return False, f"Invalid input: cannot parse n,k,d for case {ci}", 0, []
        # Validate constraints (judge input should satisfy, but keep checker robust)
        if not (2 <= n <= 10**18):
            return False, f"Invalid input: case {ci} has n={n} out of range [2..1e18]", 0, []
        if not (1 <= k <= 10**18):
            return False, f"Invalid input: case {ci} has k={k} out of range [1..1e18]", 0, []
        if not (1 <= d <= 10**18):
            return False, f"Invalid input: case {ci} has d={d} out of range [1..1e18]", 0, []
        cases.append((n, k, d))
        idx += 3
    return True, "OK", t, cases


def _prefix_sum(i: int, k: int, d: int) -> int:
    """Sum of first i terms of AP: k + (j-1)d, j=1..i. i must be >= 0."""
    if i <= 0:
        return 0
    # i * (2k + (i-1)d) // 2
    return i * (2 * k + (i - 1) * d) // 2


def _total_sum(n: int, k: int, d: int) -> int:
    return _prefix_sum(n, k, d)


def _unfairness(i: int, n: int, k: int, d: int, total: int) -> int:
    """Unfairness for split at i (1..n-1)."""
    p = _prefix_sum(i, k, d)
    return abs(2 * p - total)


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    ok, msg, t, cases = _parse_input(input_text)
    if not ok:
        return _fail(msg)

    ok, msg, out = _strip_single_trailing_newline(output_text)
    if not ok:
        return _fail(msg)

    # Strict line count: exactly t lines, no extra blank lines.
    lines = out.split("\n") if out != "" else []
    if len(lines) != t:
        return _fail(f"Expected exactly {t} output lines (one per test case), got {len(lines)}")

    for ci in range(1, t + 1):
        line = lines[ci - 1]

        if line == "":
            return _fail(f"Case {ci}: empty line; expected three integers 'umin cnt i0'")
        if line[0].isspace() or line[-1].isspace():
            return _fail(f"Case {ci}: leading/trailing whitespace is not allowed")
        if not _LINE3_RE.match(line):
            parts = line.split()
            if len(parts) != 3:
                return _fail(f"Case {ci}: expected exactly 3 integers on the line, got {len(parts)} token(s)")
            for pj, p in enumerate(parts, start=1):
                if not _INT_RE.match(p):
                    return _fail(f"Case {ci}: token {pj} is not a valid integer: {p!r}")
            return _fail(f"Case {ci}: invalid spacing; expected exactly one space between integers")

        a_str, b_str, c_str = line.split(" ")
        try:
            umin = int(a_str)
            cnt = int(b_str)
            i0 = int(c_str)
        except Exception:
            return _fail(f"Case {ci}: failed to parse integers from line")

        n, k, d = cases[ci - 1]
        max_splits = n - 1

        # Basic type/range checks.
        if umin < 0:
            return _fail(f"Case {ci}: umin must be non-negative, got {umin}")
        if cnt < 1 or cnt > max_splits:
            return _fail(f"Case {ci}: cnt={cnt} is out of range [1..n-1={max_splits}]")
        if i0 < 1 or i0 > max_splits:
            return _fail(f"Case {ci}: i0={i0} is out of range [1..n-1={max_splits}]")

        # From monotonicity of prefix sums for k>=1,d>=1, the minimum is achieved by 1 or 2 indices.
        # This is derivable from the statement and does not require searching.
        if cnt not in (1, 2):
            return _fail(f"Case {ci}: cnt must be 1 or 2, got {cnt}")
        if cnt == 2 and i0 == max_splits:
            return _fail(f"Case {ci}: cnt=2 requires two adjacent indices; i0={i0} cannot be n-1={max_splits}")

        total = _total_sum(n, k, d)

        # Simple plausibility bound: unfairness is |A-B| with A+B=total, so 0 <= U <= total.
        if umin > total:
            return _fail(f"Case {ci}: umin={umin} cannot exceed total sum {total}")

        # Consistency check with the claimed index i0 (does not prove optimality in general problems,
        # but here it validates the output is at least self-consistent).
        u_at_i0 = _unfairness(i0, n, k, d, total)
        if u_at_i0 != umin:
            return _fail(
                f"Case {ci}: umin={umin} does not match unfairness at i0={i0} (computed {u_at_i0})"
            )

        # Validate cnt claim using only adjacent indices (ties, if any, must be adjacent).
        def unfair_if_valid(idx: int):
            if 1 <= idx <= max_splits:
                return _unfairness(idx, n, k, d, total)
            return None

        if cnt == 1:
            left = unfair_if_valid(i0 - 1)
            right = unfair_if_valid(i0 + 1)
            if left == umin or right == umin:
                return _fail(
                    f"Case {ci}: cnt=1 claimed, but an adjacent index also achieves umin (tie must be reported with cnt=2)"
                )
        else:  # cnt == 2
            if umin == 0:
                return _fail(f"Case {ci}: umin=0 cannot have cnt=2 (only one split can be perfectly balanced)")
            u_next = unfair_if_valid(i0 + 1)
            if u_next != umin:
                got = "out of range" if u_next is None else str(u_next)
                return _fail(
                    f"Case {ci}: cnt=2 claimed, but i0+1={i0+1} does not achieve umin (computed {got})"
                )
            # Ensure exactly these two (no third adjacent minimizer possible, but check boundaries)
            left = unfair_if_valid(i0 - 1)
            right2 = unfair_if_valid(i0 + 2)
            if left == umin or right2 == umin:
                return _fail(
                    f"Case {ci}: cnt=2 claimed, but more than two adjacent indices achieve umin (invalid)"
                )

    return (True, "OK")


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        print("False")
    else:
        with open(in_path, "r", encoding="utf-8") as f:
            input_text = f.read()
        with open(out_path, "r", encoding="utf-8") as f:
            output_text = f.read()
        ok, _ = check(input_text, output_text)
        print("True" if ok else "False")
