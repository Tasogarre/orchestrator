"""Worked example for an isolated grader. Pass the submitted solve function to the check."""


def solve(xs):
    """Return every zero-based position with equal sums on either side, in order."""
    if any(type(x) is not int for x in xs):
        raise ValueError("expected integers")
    left = 0
    right = sum(xs)
    indices = []
    for index, value in enumerate(xs):
        right -= value
        if left == right:
            indices.append(index)
        left += value
    return indices


def check_balance_indices(candidate):
    """Distinguish positions from values even when there are repeated matches."""
    for values, expected in [
        ([2, 9, 2], [1]),
        ([7], [0]),
        ([0, 0, 0], [0, 1, 2]),
        ([3, 1, 3, 2], []),
        ([], []),
    ]:
        xs = values.copy()
        actual = candidate(xs)
        if xs != values:
            raise AssertionError(f"input changed from {values} to {xs}")
        if type(actual) is not list or any(type(i) is not int for i in actual) or actual != expected:
            raise AssertionError(f"expected indices {expected} for {values}, got {actual!r}")
