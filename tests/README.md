# Why is there a `tests` folder!?

An inline testing library with a `tests/` folder. We know.

## Why it exists

Some behaviors can only be verified by running pytest in a subprocess:

- **Flag behavior**: "Without `--inline-tests`, nothing is collected" requires running pytest *without* the flag and asserting emptiness.
- **File exclusion**: `test_*.py` files must use normal pytest collection, not our plugin.
- **Error handling**: Syntax errors in scanned files shouldn't crash collection.

These need `pytester`, which spawns isolated pytest processes.

## What we've done

Everything that *can* be inline, *is* inline:

```
src/inline_tests/__init__.py  →  decorator tests
src/inline_tests/cli.py       →  CLI tests
```

Run with `itest src/`.

This folder contains only the 6 tests that genuinely require subprocess isolation. We eat our own food everywhere else.
