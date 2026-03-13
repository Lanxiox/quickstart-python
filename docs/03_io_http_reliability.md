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

