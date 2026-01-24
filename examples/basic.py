# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Basic inline tests: colocate tests with implementation."""

from inline_tests import test


def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


# Tests live right next to the functions they test.
# Run with: pytest --inline-tests examples/01_basic.py


@test
def add_positive_numbers():
    assert add(2, 3) == 5


@test
def add_negative_numbers():
    assert add(-1, -1) == -2


@test(reason="edge case: identity")
def add_zero():
    assert add(0, 5) == 5
    assert add(5, 0) == 5


@test
def multiply_basics():
    assert multiply(3, 4) == 12
    assert multiply(0, 100) == 0
    assert multiply(-2, 3) == -6
