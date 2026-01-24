# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Using pytest fixtures with inline tests."""

from __future__ import annotations

from pathlib import Path

from inline_tests import test


class Config:
    """Application configuration."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._data: dict = {}

    def load(self) -> None:
        if self.path.exists():
            import json

            self._data = json.loads(self.path.read_text())

    def get(self, key: str, default: str = "") -> str:
        return self._data.get(key, default)

    def set(self, key: str, value: str) -> None:
        self._data[key] = value

    def save(self) -> None:
        import json

        self.path.write_text(json.dumps(self._data))


# Inline tests can use any pytest fixture.
# Built-in fixtures like tmp_path work automatically.
# Run with: pytest --inline-tests examples/04_fixtures.py


@test
def config_uses_path(tmp_path: Path) -> None:
    """tmp_path fixture provides isolated temp directory."""
    config_file = tmp_path / "config.json"
    config = Config(config_file)
    assert config.path == config_file


@test
def config_persists(tmp_path: Path) -> None:
    """Config can save and load data."""
    config_file = tmp_path / "config.json"

    # Save
    config = Config(config_file)
    config.set("name", "test")
    config.save()

    # Load in new instance
    config2 = Config(config_file)
    config2.load()
    assert config2.get("name") == "test"


@test
def config_default_value(tmp_path: Path) -> None:
    config = Config(tmp_path / "missing.json")
    assert config.get("nonexistent", "default") == "default"
