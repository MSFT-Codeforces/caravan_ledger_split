
# Generates 15 edge input files for "Caravan Ledger Split" in the requested format.

MAX = 10**18

def emit_input(idx, cases):
    # cases: list of (n,k,d)
    print(f"Input {idx}:")
    print(len(cases))
    for n, k, d in cases:
        print(f"{n} {k} {d}")
    print()

print("Test Cases:")

# 1) Minimum n, minimum k,d
emit_input(1, [
    (2, 1, 1),
])

# 2) Minimum n, maximum k,d (tests big values with smallest structure)
emit_input(2, [
    (2, MAX, MAX),
])

# 3) n=3 => split index is either 1 or 2; optimal is always i=n-1 (boundary i=n-1 behavior)
emit_input(3, [
    (3, 100, 1),
])

# 4) Exact balance umin=0 with n=3 (k=d => P(2)=T/2)
emit_input(4, [
    (3, 7, 7),
])

# 5) Two-adjacent-indices tie (cnt=2), small n=4 constructed (k=2d gives tie at i=2,3)
emit_input(5, [
    (4, 10, 5),
])

# 6) Odd minimizer index (catches bad integer-division-by-2 implementations)
emit_input(6, [
    (5, 1, 1),  # optimum at i=3 (odd)
])

# 7) Exact balance umin=0 with larger n=5 (constructed: k=4d gives balance at i=3)
emit_input(7, [
    (5, 8, 2),
])

# 8) Maximum n with small k,d (huge sums; overflow/precision stress)
emit_input(8, [
    (MAX, 1, 1),
])

# 9) Maximum n, huge k, tiny d (different numeric regime; still enormous totals)
emit_input(9, [
    (MAX, MAX, 1),
])

# 10) Maximum n, tiny k, huge d (forces last term ~1e36; overflow stress)
emit_input(10, [
    (MAX, 1, MAX),
])

# 11) All maximum (extreme overflow case: totals ~1e54)
emit_input(11, [
    (MAX, MAX, MAX),
])

# 12) Very large odd n (n=1e18-1) + mid-sized k,d (off-by-one and parity handling)
emit_input(12, [
    (MAX - 1, 123456789, 987654321),
])

# 13) Near-maximum parameters (max-1 everywhere), still astronomically large
emit_input(13, [
    (MAX, MAX - 1, MAX - 1),
])

# 14) Stress input size: t=10000 with a repeating mix including huge-n cases
cases14 = []
pattern = [
    (2, 1, 1),          # minimal structure
    (3, 7, 7),          # exact balance (umin=0)
    (4, 10, 5),         # tie (cnt=2)
    (5, 1, 1),          # odd minimizer
    (MAX, 1, 1),        # huge n
]
for i in range(10000):
    cases14.append(pattern[i % len(pattern)])
emit_input(14, cases14)

# 15) Mixed multi-case input: variety in n parity, huge d, tie, balance, huge n (tests per-file multiple cases)
emit_input(15, [
    (6, 1, 1),                  # even n, small values
    (7, 3, 2),                  # odd n, moderate
    (8, 100, 100),              # larger step, moderate n
    (5, 8, 2),                  # exact balance (umin=0)
    (4, 10, 5),                 # tie (cnt=2)
    (3, 1, MAX),                # n=3 boundary i=n-1 with huge d
    (2, MAX - 1, 1),            # n=2 with near-max k
    (MAX, 42, 1337),            # huge n with moderate k,d (different scale than all-1/all-max)
])
