import argparse
from typing import List


def fib(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed) in O(n) time."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n <= 1:
        return n

    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def fibonacci_sequence(count: int) -> List[int]:
    """Return the first `count` Fibonacci numbers starting from 0."""
    if not isinstance(count, int) or isinstance(count, bool):
        raise TypeError("count must be an integer")
    if count < 0:
        raise ValueError("count must be a non-negative integer")
    return [fib(i) for i in range(count)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Fibonacci numbers")
    parser.add_argument(
        "count",
        nargs="?",
        type=int,
        help="Number of Fibonacci terms to print (reads from stdin if omitted)",
    )
    args = parser.parse_args()

    if args.count is None:
        raw = input("Enter number of terms: ").strip()
        count = int(raw)
    else:
        count = args.count

    for value in fibonacci_sequence(count):
        print(value)


if __name__ == "__main__":
    main()
