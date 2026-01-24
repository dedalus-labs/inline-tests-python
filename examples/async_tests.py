# Copyright (c) 2026 Dedalus Labs, Inc. and its contributors
# SPDX-License-Identifier: MIT

"""Async function testing with inline tests."""

from __future__ import annotations

import asyncio

from inline_tests import test


async def fetch_data(url: str) -> dict:
    """Simulate fetching data from a URL."""
    await asyncio.sleep(0.01)  # Simulate network latency
    return {"url": url, "status": "ok"}


async def process_batch(items: list[str]) -> list[str]:
    """Process items concurrently."""

    async def process_one(item: str) -> str:
        await asyncio.sleep(0.001)
        return item.upper()

    return await asyncio.gather(*[process_one(i) for i in items])


# Async tests work out of the box.
# Run with: pytest --inline-tests examples/03_async.py


@test
async def fetch_returns_dict():
    result = await fetch_data("https://example.com")
    assert isinstance(result, dict)
    assert result["status"] == "ok"


@test
async def batch_processing():
    items = ["a", "b", "c"]
    result = await process_batch(items)
    assert result == ["A", "B", "C"]


@test(reason="verify concurrency")
async def concurrent_fetches():
    urls = ["https://a.com", "https://b.com", "https://c.com"]
    results = await asyncio.gather(*[fetch_data(u) for u in urls])
    assert len(results) == 3
    assert all(r["status"] == "ok" for r in results)
