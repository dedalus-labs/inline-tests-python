# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""License header checker and fixer for Python files.

Ensures all Python source files have the correct SPDX license header.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from enum import Enum
import json
from pathlib import Path
import re
import sys
from typing import TypeAlias


# JSON types (RFC 8259)
JSONPrimitive: TypeAlias = str | int | float | bool | None
JSONValue: TypeAlias = JSONPrimitive | dict[str, "JSONValue"] | list["JSONValue"]
JSONObject: TypeAlias = dict[str, JSONValue]


class LicenseType(str, Enum):
    """Supported license types with their SPDX headers."""

    MIT = "mit"

    @property
    def header(self) -> str:
        """SPDX license header text."""
        headers: dict[LicenseType, str] = {
            LicenseType.MIT: """# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT""",
        }
        return headers[self]


@dataclass(frozen=True, slots=True)
class LicenseConfig:
    """Directory configuration for a license type."""

    dirs: tuple[str, ...]

    @classmethod
    def from_json(cls, data: JSONObject) -> LicenseConfig:
        """Parse from JSON dict."""
        dirs_raw = data.get("dirs")
        if not isinstance(dirs_raw, list):
            return cls(dirs=())
        return cls(dirs=tuple(d for d in dirs_raw if isinstance(d, str)))


@dataclass(frozen=True, slots=True)
class Config:
    """Configuration for license header checking."""

    license_mapping: dict[LicenseType, LicenseConfig]
    exclude_patterns: tuple[str, ...]
    exclude_files: tuple[str, ...]
    remove_shebangs: bool

    @classmethod
    def default(cls) -> Config:
        """Default configuration."""
        return cls(
            license_mapping={
                LicenseType.MIT: LicenseConfig(dirs=("src", "tests", ".github/scripts")),
            },
            exclude_patterns=(
                "**/venv/**",
                "**/.venv/**",
                "**/__pycache__/**",
                "**/build/**",
                "**/dist/**",
                "**/*.egg-info/**",
                "**/node_modules/**",
                "**/.git/**",
                "**/.pytest_cache/**",
                "**/.mypy_cache/**",
                "**/migrations/**",
                "**/htmlcov/**",
                "**/.coverage/**",
                "**/references/**",
                "**/internals/**",
            ),
            exclude_files=("__init__.py",),
            remove_shebangs=True,
        )

    @classmethod
    def load(cls, path: Path | None = None) -> Config:
        """Load configuration from file, merging with defaults."""
        default = cls.default()
        config_path = path or Path(".github/license-header-config.json")

        if not config_path.exists():
            return default

        with open(config_path) as f:
            raw: object = json.load(f)

        if not isinstance(raw, dict):
            return default

        # Merge license_mapping
        license_mapping: dict[LicenseType, LicenseConfig] = dict(default.license_mapping)
        raw_mapping = raw.get("license_mapping")
        if isinstance(raw_mapping, dict):
            for key, value in raw_mapping.items():
                if isinstance(key, str) and isinstance(value, dict):
                    try:
                        license_type = LicenseType(key)
                        # Cast to expected type - JSON dicts have string keys
                        typed_value: JSONObject = value  # type: ignore[assignment]
                        license_mapping[license_type] = LicenseConfig.from_json(typed_value)
                    except ValueError:
                        pass  # Unknown license type, skip

        # Override lists if present
        exclude_patterns = default.exclude_patterns
        if "exclude_patterns" in raw and isinstance(raw["exclude_patterns"], list):
            exclude_patterns = tuple(p for p in raw["exclude_patterns"] if isinstance(p, str))

        exclude_files = default.exclude_files
        if "exclude_files" in raw and isinstance(raw["exclude_files"], list):
            exclude_files = tuple(f for f in raw["exclude_files"] if isinstance(f, str))

        remove_shebangs = default.remove_shebangs
        if "remove_shebangs" in raw and isinstance(raw["remove_shebangs"], bool):
            remove_shebangs = raw["remove_shebangs"]

        return cls(
            license_mapping=license_mapping,
            exclude_patterns=exclude_patterns,
            exclude_files=exclude_files,
            remove_shebangs=remove_shebangs,
        )


def should_skip_file(file_path: Path, config: Config) -> bool:
    """Check if a file should be skipped based on configuration."""
    for pattern in config.exclude_patterns:
        if "**" in pattern:
            if file_path.match(pattern.replace("**/", "*/")):
                return True
        elif file_path.match(pattern):
            return True

    return file_path.name in config.exclude_files


@dataclass(frozen=True, slots=True)
class FileEntry:
    """A Python file with its license metadata."""

    path: Path
    license_type: LicenseType
    header: str


def find_python_files(config: Config) -> list[FileEntry]:
    """Find all Python files and their corresponding license types."""
    entries: list[FileEntry] = []
    seen: set[Path] = set()

    for license_type, license_config in config.license_mapping.items():
        for include_dir in license_config.dirs:
            dir_path = Path(include_dir)
            if not dir_path.exists():
                print(f"Warning: Directory {include_dir} does not exist, skipping...")
                continue

            for file_path in dir_path.rglob("*.py"):
                if file_path not in seen and not should_skip_file(file_path, config):
                    seen.add(file_path)
                    entries.append(FileEntry(
                        path=file_path,
                        license_type=license_type,
                        header=license_type.header,
                    ))

    return sorted(entries, key=lambda e: e.path)


def check_license_header(file_path: Path, expected_header: str) -> bool:
    """Check if a file has the correct license header."""
    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()

        # Remove any shebang line for checking
        if content.startswith("#!"):
            first_newline = content.find("\n")
            if first_newline != -1:
                content = content[first_newline + 1 :].lstrip()

        expected = expected_header.replace("\r\n", "\n").strip()
        return content.strip().startswith(expected)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return False


def fix_license_header(file_path: Path, expected_header: str, *, remove_shebang: bool = True) -> bool:
    """Fix the license header in a file."""
    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()

        original_content = content

        # Remove shebang if present and configured
        if remove_shebang and content.startswith("#!"):
            first_newline = content.find("\n")
            if first_newline != -1:
                content = content[first_newline + 1 :]
            else:
                content = ""

        # Remove any existing license headers
        license_patterns = [
            r"^# Copyright \(c\) \d+ .+\n# SPDX-License-Identifier: .+\n\n?",
            r"^# =+\n(?:# .+\n)*# =+\n\n?",
        ]

        for pattern in license_patterns:
            while True:
                content = content.lstrip()
                match = re.match(pattern, content, re.MULTILINE)
                if match:
                    content = content[match.end() :]
                else:
                    break

        # Add the correct license header
        content = content.lstrip()
        if content:
            new_content = expected_header + "\n\n" + content
        else:
            new_content = expected_header + "\n"

        if new_content != original_content:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)

        return True

    except Exception as e:
        print(f"Error fixing {file_path}: {e}")
        return False


def main() -> int:
    """Main function."""
    parser = argparse.ArgumentParser(description="Check and fix license headers in Python files")
    parser.add_argument("--check", action="store_true", help="Check files only (exit with error if missing)")
    parser.add_argument("--fix", action="store_true", help="Fix missing or incorrect headers")
    parser.add_argument("--verbose", action="store_true", help="Show all files being checked")

    args = parser.parse_args()

    if not args.check and not args.fix:
        parser.error("Please specify either --check or --fix")

    config = Config.load()
    python_files = find_python_files(config)

    if not python_files:
        print("No Python files found in configured directories.")
        return 0

    print(f"Found {len(python_files)} Python files to check")

    incorrect_headers: list[FileEntry] = []
    fixed_files: list[Path] = []

    for entry in python_files:
        has_correct_header = check_license_header(entry.path, entry.header)

        if args.verbose or not has_correct_header:
            status = "✓" if has_correct_header else "✗"
            print(f"{status} {entry.path} [{entry.license_type}]")

        if not has_correct_header:
            incorrect_headers.append(entry)

            if args.fix:
                if fix_license_header(entry.path, entry.header, remove_shebang=config.remove_shebangs):
                    fixed_files.append(entry.path)
                    print(f"  → Fixed {entry.path}")
                else:
                    print(f"  → Failed to fix {entry.path}")

    if incorrect_headers:
        print(f"\n{len(incorrect_headers)} files have incorrect license headers")

        if args.fix:
            print(f"{len(fixed_files)} files were fixed")
            if len(fixed_files) < len(incorrect_headers):
                print(f"{len(incorrect_headers) - len(fixed_files)} files could not be fixed")
                return 1
        else:
            print("\nRun with --fix to automatically fix headers")
            return 1
    else:
        print("\nAll files have correct license headers ✓")

    return 0


if __name__ == "__main__":
    sys.exit(main())
