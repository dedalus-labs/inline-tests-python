# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Plugin tests requiring subprocess isolation. See README.md."""

from typing import TYPE_CHECKING


if TYPE_CHECKING:
    import pytest


def test_flag_enables_collection(pytester: "pytest.Pytester") -> None:
    """--inline-tests collects @test functions."""
    pytester.makepyfile(
        mymodule="""
from inline_tests import test

@test
def works():
    assert True
"""
    )
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes(passed=1)


def test_no_flag_no_collection(pytester: "pytest.Pytester") -> None:
    """Without --inline-tests, @test is invisible."""
    pytester.makepyfile(
        mymodule="""
from inline_tests import test

@test
def should_not_run():
    assert False
"""
    )
    result = pytester.runpytest("-v")
    result.assert_outcomes(passed=0, failed=0)


def test_test_files_use_normal_pytest(pytester: "pytest.Pytester") -> None:
    """test_*.py collected normally, not as inline."""
    pytester.makepyfile(test_normal="def test_regular(): assert True")
    result = pytester.runpytest("-v")
    result.assert_outcomes(passed=1)


def test_syntax_error_skipped(pytester: "pytest.Pytester") -> None:
    """Bad syntax doesn't crash collection."""
    pytester.makepyfile(mymodule="@test\ndef broken(:\n    pass")
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes()


def test_no_decorator_no_import(pytester: "pytest.Pytester") -> None:
    """Files without @test/@it are never imported."""
    pytester.makepyfile(
        mymodule="""
raise RuntimeError("Should not be imported")
"""
    )
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes()


def test_reexport_not_duplicated(pytester: "pytest.Pytester") -> None:
    """Imported @test functions collected once, at origin."""
    pytester.makepyfile(
        helper="""
from inline_tests import test

@test
def shared():
    assert True
"""
    )
    pytester.makepyfile(
        mymodule="""
from helper import shared
from inline_tests import test

@test
def local():
    assert True
"""
    )
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes(passed=2)


def test_class_methods_without_class_decorator(pytester: "pytest.Pytester") -> None:
    """@test on methods works without @test on class."""
    pytester.makepyfile(
        mymodule="""
from inline_tests import test

class ValidationTests:
    @test
    def rejects_empty(self):
        assert True

    @test
    def accepts_valid(self):
        assert True

    def helper_not_a_test(self):
        pass
"""
    )
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes(passed=2)


def test_async_functions_run_with_asyncio(pytester: "pytest.Pytester") -> None:
    """Async @test functions run via pytest-asyncio."""
    pytester.makepyfile(
        mymodule="""
import asyncio
from inline_tests import test

async def fetch_data():
    await asyncio.sleep(0.001)
    return {"status": "ok"}

@test
async def fetches_correctly():
    result = await fetch_data()
    assert result["status"] == "ok"
"""
    )
    # Need asyncio_mode=auto for pytest-asyncio
    pytester.makeini("""
[pytest]
asyncio_mode = auto
""")
    result = pytester.runpytest("--inline-tests", "-v")
    result.assert_outcomes(passed=1)
