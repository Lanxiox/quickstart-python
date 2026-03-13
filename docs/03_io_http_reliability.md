# 03 IO / HTTP / Reliability

对应脚本：`lessons/03_io_http_errors.py`

## 学习目标

- 用 `pathlib.Path` 做路径/目录管理
- 文件读写 JSON：确保编码、缩进、尾随换行一致（利于 diff）
- 通过重试、超时与异常分层，让网络逻辑更健壮

## 为什么用 MockTransport？

真实 HTTP 会受网络/平台影响，学习时更需要：

- **可重复**：每次运行结果一致
- **可测试**：不依赖外网、不需要 API Key
- **可控失败**：可以模拟 500/超时等场景

本项目用 `httpx.MockTransport` 在内存里模拟“先失败再成功”的请求，演示重试逻辑。

## 运行方式

```bash
uv run python lessons/03_io_http_errors.py
```

---

## 路径与 JSON 文件读写

`FetchSpec` 把“要请求什么 + 写到哪里”打包成一个对象：

```python
@dataclass(slots=True)
class FetchSpec:
    url: str
    out_path: Path
```

配合 `write_json` / `read_json`：

```python
def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
```

- `parent.mkdir(..., exist_ok=True)`：确保目录存在，避免 `FileNotFoundError`
- `ensure_ascii=False`：支持中文
- 统一加上一个 `\n` 结尾，方便 git diff

**练习：**

- 给 `write_json` 增加一个 `sort_keys: bool = True` 参数，控制是否对 key 排序。

---

## 重试与递增退避

`fetch_json_with_retry` 的简化逻辑：

```python
for i in range(attempts):
    try:
        resp = client.get(...)
        ...
        return resp.json()
    except (...):
        time.sleep(base_sleep_s * (2**i))
raise RuntimeError(...)
```

- 第 0 次重试：等待 `base_sleep_s`
- 第 1 次重试：等待 `base_sleep_s * 2`
- 第 2 次重试：等待 `base_sleep_s * 4`

这种几何级数的等待方式在真实系统里非常常见，可以减轻服务端压力。

**练习：**

- 把捕获的异常拆成两类：
  - “可以重试”的异常（超时、5xx）
  - “不应该重试”的异常（4xx，例如 404）

---

## 为何要用 MockTransport？

真实 HTTP 存在很多不稳定因素：网络、DNS、代理、远端服务本身等。学习语法和结构时，我们更希望：

- 每次运行都能得到**完全相同**的行为
- 可以**精确控制**第几次请求失败/成功
- 在任意时候都不需要 API Key

所以这里用：

```python
transport = httpx.MockTransport(handler)
client = httpx.Client(transport=transport, base_url="https://mock.local")
```

请求都不会离开你的进程，完全在内存里完成。

---

## 使用建议

1. 先运行一遍：

```bash
uv run python lessons/03_io_http_errors.py
```

2. 修改 `build_mock_client`，尝试：
   - 始终返回 500
   - 第一、二次返回 500，第三次返回 200
3. 对比不同 `attempts` 下的表现，体会重试逻辑的好处和局限。

