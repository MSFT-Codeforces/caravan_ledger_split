import sys


def prefix_sum(term_count: int, first_value: int, difference: int) -> int:
    """
    Compute the sum of the first `term_count` terms of an arithmetic progression.

    The progression is: first_value, first_value + difference, ...

    Args:
        term_count: Number of terms to sum (non-negative integer).
        first_value: The first term of the progression.
        difference: Common difference between consecutive terms.

    Returns:
        The integer sum of the first `term_count` terms.
    """
    linear_factor = 2 * first_value + (term_count - 1) * difference
    return term_count * linear_factor // 2


def signed_difference(
    split_index: int,
    first_value: int,
    difference: int,
    total_sum: int,
) -> int:
    """
    Compute G(i) = 2 * P(i) - T for a given split index i.

    Args:
        split_index: Split position i (1 <= i <= n-1).
        first_value: The first term k.
        difference: The common difference d.
        total_sum: Total sum T = P(n).

    Returns:
        The signed difference G(i).
    """
    left_sum = prefix_sum(split_index, first_value, difference)
    return 2 * left_sum - total_sum


def solve_test_case(crate_count: int, first_value: int, difference: int) -> str:
    """
    Solve one test case and return the formatted answer.

    Args:
        crate_count: Number of crates n (n >= 2).
        first_value: The first crate value k.
        difference: The common difference d.

    Returns:
        A string formatted as "umin cnt i0".
    """
    total_sum = prefix_sum(crate_count, first_value, difference)
    last_index = crate_count - 1

    last_signed = signed_difference(
        last_index, first_value, difference, total_sum
    )
    if last_signed <= 0:
        return f"{abs(last_signed)} 1 {last_index}"

    low_index = 1
    high_index = last_index

    while high_index - low_index > 1:
        middle_index = (low_index + high_index) // 2
        middle_signed = signed_difference(
            middle_index, first_value, difference, total_sum
        )
        if middle_signed <= 0:
            low_index = middle_index
        else:
            high_index = middle_index

    low_unfairness = abs(
        signed_difference(low_index, first_value, difference, total_sum)
    )
    high_unfairness = abs(
        signed_difference(high_index, first_value, difference, total_sum)
    )

    minimum_unfairness = min(low_unfairness, high_unfairness)
    optimal_count = int(low_unfairness == minimum_unfairness) + int(
        high_unfairness == minimum_unfairness
    )
    smallest_index = low_index if low_unfairness <= high_unfairness else high_index

    return f"{minimum_unfairness} {optimal_count} {smallest_index}"


def main() -> None:
    """
    Read input, solve all test cases, and write outputs.
    """
    tokens = sys.stdin.buffer.read().split()
    test_count = int(tokens[0])

    token_index = 1
    outputs: list = []

    for case_number in range(test_count):
        crate_count = int(tokens[token_index])
        first_value = int(tokens[token_index + 1])
        difference = int(tokens[token_index + 2])
        token_index += 3

        outputs.append(solve_test_case(crate_count, first_value, difference))

    sys.stdout.write("\n".join(outputs))


if __name__ == "__main__":
    main()