from __future__ import annotations

"""
03 IO / HTTP / 错误处理：

- 练习“工程里常见的小而全的 IO + 网络函数”：
  - 用 dataclass 表达“请求配置”（FetchSpec）
  - 用 httpx.Client + MockTransport 模拟 HTTP 请求
  - 用重试 + 递增退避（exponential backoff）提高健壮性
  - 用 pathlib / json 做稳定的 JSON 文件读写

所有 HTTP 调用都在本地 mock，不依赖外网和 API Key。
"""

import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import httpx


@dataclass(slots=True)
class FetchSpec:
    """请求“规格书”：把一个抓取任务需要的信息绑定成一个对象。"""

    url: str
    out_path: Path


class RetryableHTTPError(RuntimeError):
    """用于标记“可以重试”的 HTTP 错误类型。"""

    pass


def fetch_json_with_retry(
    client: httpx.Client,
    url: str,
    *,
    attempts: int = 3,
    base_sleep_s: float = 0.05,
) -> dict:
    last_exc: Exception | None = None
    for i in range(attempts):
        try:
            resp = client.get(url, timeout=1.0)
            if resp.status_code >= 500:
                raise RetryableHTTPError(f"server error {resp.status_code}")
            resp.raise_for_status()
            return cast(dict[str, Any], resp.json())
        except (
            httpx.TimeoutException,
            httpx.TransportError,
            RetryableHTTPError,
            httpx.HTTPStatusError,
        ) as e:
            last_exc = e
            time.sleep(base_sleep_s * (2**i))
    raise RuntimeError(f"failed after {attempts} attempts: {url}") from last_exc


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path) -> dict[str, Any]:
    return cast(dict[str, Any], json.loads(path.read_text(encoding="utf-8")))


def build_mock_client() -> httpx.Client:
    calls: dict[str, int] = {"count": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["count"] += 1
        # First call fails (500), then succeed.
        if calls["count"] == 1:
            return httpx.Response(500, json={"ok": False, "step": "first"})
        return httpx.Response(
            200,
            json={"ok": True, "url": str(request.url), "calls": calls["count"]},
        )

    transport = httpx.MockTransport(handler)
    return httpx.Client(transport=transport, base_url="https://mock.local")


def main() -> None:
    """
    把上面所有小拼块串起来：

    1. 构造 FetchSpec：要请求哪个 url、结果存到哪里
    2. 用 mock client 调用 fetch_json_with_retry
    3. 把结果写到磁盘，再读回来，确认写入成功

    建议练习：
    - 把 attempts 改成 1，看重试失败时抛出的异常信息；
    - 把 MockTransport 改成“永远 500”，体会重试逻辑；
    - 新增一个字段，比如 `fetched_at` 时间戳，一起写入/读出。
    """
    spec = FetchSpec(url="/data", out_path=Path("data") / "fetch_result.json")
    client = build_mock_client()
    with client:
        data = fetch_json_with_retry(client, spec.url, attempts=3)

    write_json(spec.out_path, data)
    loaded = read_json(spec.out_path)
    assert loaded["ok"] is True
    assert loaded["calls"] == 2  # one failure + one success

    print(f"03_io_http_errors: PASS (wrote {spec.out_path.as_posix()})")


if __name__ == "__main__":
    main()

