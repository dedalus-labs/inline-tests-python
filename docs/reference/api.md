---
description: The public API for inline-tests. Two decorators and one constant.
---

# API Reference

## inline_tests

::: inline_tests
    options:
      show_root_heading: false
      members:
        - test
        - it
        - MARKER
        - __version__

## Decorator

### test

```python
@test
def my_test():
    ...

@test(reason="why this test exists")
def my_test():
    ...
```

Marks a function or class as an inline test.

**Parameters:**

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `reason` | `str` | No | Documentation for why the test exists |

**Returns:** The original function, unchanged except for a marker attribute.

### it

Alias for `test`. Use for BDD-style test names:

```python
@it
def should_handle_empty_input():
    ...
```

## Constants

### MARKER

```python
MARKER: Final[str] = "__inline_test__"
```

The attribute name set on decorated functions. Used internally by the plugin for collection.

### __version__

```python
__version__: str
```

Package version string, read from package metadata.

## Plugin hooks

The plugin registers these pytest hooks:

- `pytest_addoption` - Adds `--inline-tests` flag
- `pytest_collect_file` - Collects `@test`-decorated items from non-test files
- `pytest_collection_modifyitems` - Deduplicates items between collectors
