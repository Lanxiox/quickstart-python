from __future__ import annotations

"""
04 Async / 并发：

- 通过一个可控的小例子感受“串行 vs 并发”的时间差异
- 使用 `asyncio`、`Semaphore`、`TaskGroup` 以及 `httpx.AsyncClient` + `MockTransport`
"""

import asyncio
import time
from dataclasses import dataclass
from typing import Any, cast

import httpx


@dataclass(slots=True)
class Job:
    """描述一个“要请求哪个路径、延迟多少毫秒”的小任务。"""

    path: str
    delay_ms: int


def build_async_mock_transport() -> httpx.MockTransport:
    """构造一个异步 MockTransport，用 query 参数里的 delay_ms 来控制延迟。"""
    async def handler(request: httpx.Request) -> httpx.Response:
        # Encode delay in query (?delay_ms=...)
        delay_ms = int(request.url.params.get("delay_ms", "0"))
        await asyncio.sleep(delay_ms / 1000.0)
        return httpx.Response(
            200,
            json={"ok": True, "path": request.url.path, "delay_ms": delay_ms},
        )

    return httpx.MockTransport(handler)


async def fetch_one(client: httpx.AsyncClient, job: Job, sem: asyncio.Semaphore) -> dict:
    """
    在受 Semaphore 控制的并发窗口内执行一个 HTTP 请求。

    - `async with sem` 控制同一时刻最多有多少个并发任务进入
    """

    async with sem:
        resp = await client.get(job.path, params={"delay_ms": job.delay_ms}, timeout=2.0)
        resp.raise_for_status()
        return cast(dict[str, Any], resp.json())


async def run_all(jobs: list[Job], *, concurrency: int) -> list[dict]:
    sem = asyncio.Semaphore(concurrency)
    transport = build_async_mock_transport()
    async with httpx.AsyncClient(transport=transport, base_url="https://mock.local") as client:
        results: list[dict] = []
        async with asyncio.TaskGroup() as tg:
            tasks = [tg.create_task(fetch_one(client, j, sem)) for j in jobs]
        for t in tasks:
            results.append(t.result())
        return results


def main() -> None:
    """分别以 concurrency=1 和 4 跑一遍任务，对比耗时差异。"""
    jobs = [
        Job(path="/a", delay_ms=120),
        Job(path="/b", delay_ms=120),
        Job(path="/c", delay_ms=120),
        Job(path="/d", delay_ms=120),
    ]

    t0 = time.perf_counter()
    res1 = asyncio.run(run_all(jobs, concurrency=1))
    t1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = asyncio.run(run_all(jobs, concurrency=4))
    t2 = time.perf_counter() - t0

    assert len(res1) == len(res2) == 4
    assert {r["path"] for r in res2} == {"/a", "/b", "/c", "/d"}
    assert t2 < t1  # concurrency should be faster in this mocked scenario

    print(f"04_async_concurrency: PASS (serial={t1:.3f}s, concurrent={t2:.3f}s)")


if __name__ == "__main__":
    main()

