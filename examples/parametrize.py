# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Parametrized tests with @pytest.mark.parametrize."""

from __future__ import annotations

import pytest

from inline_tests import test


def fizzbuzz(n: int) -> str:
    """Classic FizzBuzz."""
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def is_palindrome(s: str) -> bool:
    """Check if string is a palindrome (case-insensitive)."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# Combine @test with @pytest.mark.parametrize for table-driven tests.
# Run with: pytest --inline-tests examples/05_parametrize.py -v


@test
@pytest.mark.parametrize(
    "n,expected",
    [
        (1, "1"),
        (2, "2"),
        (3, "Fizz"),
        (5, "Buzz"),
        (15, "FizzBuzz"),
        (30, "FizzBuzz"),
    ],
)
def fizzbuzz_cases(n: int, expected: str) -> None:
    assert fizzbuzz(n) == expected


@test
@pytest.mark.parametrize(
    "s,expected",
    [
        ("radar", True),
        ("hello", False),
        ("A man a plan a canal Panama", True),
        ("", True),
        ("a", True),
    ],
)
def palindrome_cases(s: str, expected: bool) -> None:
    assert is_palindrome(s) == expected


@test
@pytest.mark.parametrize("n", [3, 6, 9, 12, 99])
def multiples_of_three_fizz(n: int) -> None:
    result = fizzbuzz(n)
    # Multiples of 3 (but not 15) should contain "Fizz"
    if n % 15 != 0:
        assert result == "Fizz"
