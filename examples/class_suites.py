# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Class-based test suites for grouping related tests."""

from __future__ import annotations

from inline_tests import test


class Stack:
    """Simple LIFO stack."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item: object) -> None:
        self._items.append(item)

    def pop(self) -> object:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> object:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    @property
    def is_empty(self) -> bool:
        return len(self._items) == 0


# Group related tests in a class. Only methods need @test - class is just for organization.
# Run with: itest examples/class_suites.py -v


class StackSuite:
    """Tests for Stack implementation."""

    @test
    def starts_empty(self):
        s = Stack()
        assert s.is_empty
        assert len(s) == 0

    @test
    def push_adds_item(self):
        s = Stack()
        s.push(1)
        assert not s.is_empty
        assert len(s) == 1

    @test
    def pop_removes_item(self):
        s = Stack()
        s.push("x")
        assert s.pop() == "x"
        assert s.is_empty

    @test
    def lifo_order(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    @test
    def peek_does_not_remove(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert len(s) == 1


class StackErrorsSuite:
    """Tests for Stack error conditions."""

    @test
    def pop_empty_raises(self):
        import pytest

        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    @test
    def peek_empty_raises(self):
        import pytest

        s = Stack()
        with pytest.raises(IndexError):
            s.peek()
