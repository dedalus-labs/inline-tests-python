# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""BDD-style tests using @it alias."""

from inline_tests import it


class User:
    """Simple user model."""

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        self._active = True

    def deactivate(self) -> None:
        self._active = False

    @property
    def is_active(self) -> bool:
        return self._active

    def __repr__(self) -> str:
        status = "active" if self._active else "inactive"
        return f"User({self.name!r}, {status})"


# BDD-style: describe behavior with @it
# Run with: pytest --inline-tests examples/02_bdd_style.py


@it
def should_create_user_with_name_and_email():
    user = User("Alice", "alice@example.com")
    assert user.name == "Alice"
    assert user.email == "alice@example.com"


@it
def should_be_active_by_default():
    user = User("Bob", "bob@example.com")
    assert user.is_active is True


@it(reason="users can be deactivated")
def should_deactivate_user():
    user = User("Charlie", "charlie@example.com")
    user.deactivate()
    assert user.is_active is False


@it
def should_have_readable_repr():
    user = User("Diana", "diana@example.com")
    assert "Diana" in repr(user)
    assert "active" in repr(user)
