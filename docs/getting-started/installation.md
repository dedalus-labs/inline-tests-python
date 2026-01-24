---
description: Install inline-tests via uv or pip. Optional extras available for async, mocking, and coverage.
---

# Installation

## Recommended: uv tool

```bash
uv tool install inline-tests
```

This gives you `itest` globally. For one-off use:

```bash
uvx inline-tests
```

## As a project dependency

```bash
uv add inline-tests --group dev
```

Or with pip:

```bash
pip install inline-tests
```

## With extras

inline-tests bundles common testing dependencies as optional extras:

```bash
# Everything
uv tool install inline-tests[full]

# Async testing (pytest-asyncio, anyio, pyleak)
uv tool install inline-tests[async]

# Core testing extras (async + mock + coverage)
uv tool install inline-tests[essentials]
```

See [Extras](../reference/extras.md) for the full list.

## Verify installation

```bash
itest --version
```

You should see the pytest version. inline-tests is a pytest plugin, so it uses pytest's CLI.
