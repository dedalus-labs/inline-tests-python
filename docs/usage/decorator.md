---
description: The @test decorator marks functions as tests. Here's everything it can do.
---

# The Decorator

## Basic usage

```python
from inline_tests import test

@test
def my_test():
    assert True
```

The decorator marks the function. Nothing else changes. The function still exists at runtime and can be called normally.

## @it alias

For BDD-style naming:

```python
from inline_tests import it

@it
def should_return_empty_list_for_no_input():
    assert process([]) == []
```

`it` is literally `test`. Same function, different name.

## With reason

Document why a test exists:

```python
@test(reason="regression: issue #42")
def handles_unicode_input():
    assert parse("é") == "é"
```

The reason is stored but not currently displayed. Future versions may surface it in reports.

## Test classes

Group related tests:

```python
class ValidationTests:
    @test
    def rejects_empty(self):
        assert validate("") is False

    @test
    def accepts_valid(self):
        assert validate("hello") is True
```

Only the methods need `@test`. The class is just for organization.

## Async tests

Works with pytest-asyncio:

```python
@test
async def fetches_data():
    result = await fetch("https://api.example.com")
    assert result.status == 200
```

Requires `inline-tests[async]` or `pytest-asyncio` installed separately.

## Production considerations

Unlike Rust's `#[cfg(test)]`, Python can't compile out decorated functions. They exist at runtime.

For zero overhead in production:

```python
try:
    from inline_tests import test
except ImportError:
    test = lambda f=None, **_: f if f else (lambda x: x)
```

Or simply keep inline-tests as a dev dependency. The decorator itself costs nothing if you don't run `itest`.
