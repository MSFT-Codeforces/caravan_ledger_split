
import random

def format_input(t, cases):
    assert t == len(cases)
    lines = [str(t)]
    for n, k, d in cases:
        lines.append(f"{n} {k} {d}")
    return "\n".join(lines)

def print_labeled_input(idx, s):
    print(f"Input {idx}:")
    print(s)
    print()  # blank line between inputs

# -------------------------
# Construct 10 large inputs
# -------------------------

inputs = []

# Input 1: Absolute max parameters (overflow killer; breaks 128-bit easily)
inputs.append(format_input(1, [
    (10**18, 10**18, 10**18),
]))

# Input 2: Huge n, huge d, tiny k (d dominates; optimum around ~0.707n, not n/2)
inputs.append(format_input(1, [
    (10**18, 1, 10**18),
]))

# Input 3: Huge n, huge k, tiny d (k dominates; different numeric regime; still large)
inputs.append(format_input(1, [
    (10**18, 10**18, 1),
]))

# Input 4: Boundary/off-by-one traps with huge values but small n (necessary to make i=1 / i=n-1 relevant)
inputs.append(format_input(3, [
    (2, 10**18, 10**18),
    (3, 10**18 - 123, 10**18 - 7),
    (4, 10**18 - 999999937, 10**18 - 99991),
]))

# Input 5: Exact balance (umin = 0) with large n; also makes optimal index odd
# Construction: n=2m, i=m+1 gives exact balance for d=1 and k = m(m-2)/2 (m even).
m = 1_400_000_000  # even, large; keeps k <= 1e18
n = 2 * m
d = 1
k = m * (m - 2) // 2
inputs.append(format_input(1, [
    (n, k, d),
]))

# Input 6: Two-adjacent-indices tie (cnt = 2) with large n
# Construction: n=2m, i=m tie if d=1 and k = m(m-1).
m = 1_000_000_000
n = 2 * m
d = 1
k = m * (m - 1)
inputs.append(format_input(1, [
    (n, k, d),
]))

# Input 7: Huge odd n + huge d (forces careful candidate checking; overflow-heavy)
inputs.append(format_input(1, [
    (10**18 - 1, 1, 10**18),
]))

# Input 8: Mixed large cases (some fit in 128-bit; some do not) to catch type/overflow assumptions
inputs.append(format_input(5, [
    (10**18, 1, 1),                 # large n, tiny values (often within 128-bit if careful)
    (10**18, 10**18, 2),             # near-max k, small d
    (10**18 - 2, 10**18, 1),         # even/odd and boundary changes
    (10**12, 10**18, 10**18),        # still huge magnitude but smaller n
    (10**15 + 37, 9999999967, 99991) # large n with moderate k,d to exercise formula correctness
]))

# Input 9: Stress: t = 10000 with large values (performance + many varied regimes)
random.seed(123456)
cases = []
for i in range(10_000):
    r = i % 5
    if r == 0:
        n = 10**18 - random.randrange(0, 10**6)   # near max n
        k = random.randrange(1, 10**18 + 1)
        d = random.randrange(1, 10**18 + 1)
    elif r == 1:
        n = 10**18
        k = random.randrange(1, 10**18 + 1)
        d = 1  # small d regime
    elif r == 2:
        n = 10**18 - 1
        k = 1
        d = random.randrange(10**18 - 10**6, 10**18 + 1)  # huge d regime
    elif r == 3:
        n = 2_000_000_000 + (i // 5)  # ~2e9 scale, still large
        k = random.randrange(1, 10**18 + 1)
        d = random.randrange(1, 10**6 + 1)  # medium d
    else:
        n = 10**12 + i
        k = 10**18 - random.randrange(0, 10**6)
        d = 10**18 - random.randrange(0, 10**6)

    if n < 2:
        n = 2
    if n > 10**18:
        n = 10**18

    cases.append((n, k, d))

inputs.append(format_input(len(cases), cases))

# Input 10: Precision/rounding hazard: huge values with "prime-ish" numbers
inputs.append(format_input(2, [
    (10**18, 999999999999999937, 999999999999999929),
    (10**18 - 12345, 999999999999999989, 999999999999999983),
]))

# -------------------------
# Print in the requested labeled format
# -------------------------
print("Test Cases: ")
for idx, s in enumerate(inputs, start=1):
    print_labeled_input(idx, s)
