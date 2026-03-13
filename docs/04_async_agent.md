# 04 Async / Concurrency / Agent Loop

对应脚本：

- `lessons/04_async_concurrency.py`
- `lessons/05_agent_minimal.py`

## 04 asyncio 并发心智模型（极简版）

- **并发 ≠ 并行**：I/O 等待期间让出执行权，提高吞吐
- **Semaphore**：限制并发量，避免把资源打爆
- **TaskGroup（3.11+）**：结构化并发，异常传播更清晰

本项目用 async 的 `MockTransport` + `asyncio.sleep` 模拟延迟，能稳定观察到并发带来的加速。

## 05 最小 Agent Loop（可测试）

一个可维护的“工具调用 Agent”通常要有：

- **工具注册表**：工具名 → 函数
- **结构化动作**：Action(name, arguments)（pydantic 校验）
- **安全边界**：文件读写限制在 `sandbox_files/`
- **可替换模型**：把“模型决策”抽象成函数（这里用规则模型，避免依赖真实 LLM）

## 运行方式

```bash
uv run python lessons/04_async_concurrency.py
uv run python lessons/05_agent_minimal.py
```

