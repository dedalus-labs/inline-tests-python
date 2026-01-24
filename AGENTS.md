# Guidelines for Coding Agents

inline-tests is a pytest plugin for colocating tests with implementation.

## Quick Reference

| What | Where |
|------|-------|
| Decorator | `src/inline_tests/__init__.py` |
| Plugin | `src/inline_tests/plugin.py` |
| Types | `src/inline_tests/_types.py` |
| CLI | `src/inline_tests/cli.py` |
| Tests | `tests/test_plugin.py` + `itest src/` |

## Before You Code

This is a thin wrapper around pytest. The entire library is ~200 lines. Before adding anything, ask: does pytest already do this?

1. Grep pytest's source (cloned locally in `pytest/`)
2. Check if the behavior you want is just pytest's default
3. Understand where inline-tests ends and pytest begins

## Architecture

The `@test` decorator sets an attribute. That's it.

```python
setattr(target, MARKER, reason or True)
return target
```

The plugin scans Python files for this attribute during collection. Files without `@test` or `@it` in their source text are never imported. Files with the decorator get AST-parsed to confirm actual usage, then collected via pytest's standard machinery.

We delegate to `_genfunctions` for parametrization and fixture injection. No reimplementation.

## Type System

All string constants live in `_types.py` as enums or typed constants:

```python
class DecoratorName(str, Enum):
    TEST = "test"
    IT = "it"

MARKER: Final[str] = "__inline_test__"
DECORATOR_NAMES: Final[frozenset[str]] = frozenset(d.value for d in DecoratorName)
```

No raw strings scattered through the codebase. If you need a new decorator name, add it to the enum.

## Self-Hosted Tests

Decorator tests live in `src/inline_tests/__init__.py`. Run with `itest src/`.

The `tests/` folder exists only for tests requiring subprocess isolation (pytester). See `tests/README.md`.

## Development

```bash
uv sync                           # Install
uv run ruff check src tests       # Lint
uv run ruff format src tests      # Format
uv run ty check src               # Type check
uv run pytest                     # Integration tests
uv run itest src/                 # Self-hosted tests
uv run prek run --all-files       # All hooks
```

### Docs

```bash
uv sync --group docs              # Install docs deps
uv run mkdocs serve               # Preview at localhost:8000
uv run mkdocs build               # Build to site/
```

## Docs and Code Together

When you change behavior, update the docs. They live in `docs/` and are built with mkdocs.

- **New feature?** Add to `docs/usage/` or `docs/reference/`
- **Changed API?** Update `docs/reference/api.md`
- **New extra?** Update `docs/reference/extras.md`
- **README examples?** Make sure they still work

The docs are the contract. If it's not documented, it doesn't exist.

## When In Doubt

Is this pytest's job? Don't implement it.

Can you do it in under 10 lines? Probably.

Does it require a new dependency? Probably not worth it.

Will users actually need this? Ask first.
