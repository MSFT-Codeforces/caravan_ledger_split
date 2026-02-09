
# Generates 15 small input test cases for "Caravan Ledger Split"
# Prints them in the exact requested display format.

testcases = []

# 1) Minimum n boundary (only one valid split)
testcases.append("1\n2 1 1\n")

# 2) Exact balance (umin = 0) with tiny n
testcases.append("1\n3 1 1\n")

# 3) Two-adjacent-indices tie (cnt = 2) for simple AP
testcases.append("1\n8 1 1\n")

# 4) Another adjacent tie, very small, different parameters
testcases.append("1\n4 2 1\n")

# 5) Skewed distribution: d >> k (later terms dominate more)
testcases.append("1\n6 1 10\n")

# 6) Skewed distribution: k >> d (almost constant sequence)
testcases.append("1\n10 50 1\n")

# 7) Best split at i = n-1 (boundary near end), n=3
testcases.append("1\n3 1 5\n")

# 8) Best split at i = n-1 (boundary near end), n=4
testcases.append("1\n4 1 10\n")

# 9) Case where optimal i is odd (catches bad integer-division-by-2 sum formulas)
testcases.append("1\n5 1 1\n")

# 10) General medium-small case (nontrivial k and d)
testcases.append("1\n7 3 2\n")

# 11) Two-adjacent-indices tie with non-unit d (scaled version)
testcases.append("1\n8 2 2\n")

# 12) Multi-test input (t > 1) to verify parsing and per-test isolation
testcases.append("3\n2 7 3\n5 2 4\n9 1 3\n")

# 13) Another multi-test input, more variety
testcases.append("5\n2 5 1\n3 2 2\n4 7 1\n6 3 3\n8 1 4\n")

# 14) Larger small-n exact balance (umin = 0) not at the center
testcases.append("1\n20 1 1\n")

# 15) Even-valued progression, moderate n
testcases.append("1\n15 2 2\n")

print("**Test Cases: **")
for idx, tc in enumerate(testcases, 1):
    print(f"Input {idx}:")
    print(tc.strip())
    if idx != len(testcases):
        print()
