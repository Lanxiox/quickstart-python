## learn-python（uv 单项目 + 5 个可运行练习）

这个仓库是一个**可复现的 Python 学习工程骨架**：用 `uv` 管理解释器/虚拟环境/锁文件，并提供 5 个面向 LLM/Agent 工程实践的练习脚本（不依赖任何 API Key）。

### 快速开始

- **运行任意脚本（推荐）**：

```bash
uv run python lessons/01_python_core.py
```

- **同步依赖（已生成 `uv.lock`，需要时可重复执行）**：

```bash
uv sync
```

### 练习列表

- `lessons/01_python_core.py`：核心语法与工程化写法（迭代/生成器/异常/上下文管理器）
- `lessons/02_oop_and_types.py`：OOP + typing + pydantic（结构化数据模型：Message/ToolCall/ToolResult）
- `lessons/03_io_http_errors.py`：文件 IO + HTTP + 重试（使用 `httpx.MockTransport`，不依赖外网）
- `lessons/04_async_concurrency.py`：asyncio + TaskGroup + 并发控制（同样用 mock transport）
- `lessons/05_agent_minimal.py`：最小可测试 Agent 循环（规则“模型” + 工具注册/路由 + 沙盒文件读写）

### 文档导航

- `docs/00_setup_uv.md`：uv 基础与常用命令
- `docs/01_python_core.md`：核心语法要点与练习目标
- `docs/02_oop_types_validation.md`：类型系统与 pydantic 校验
- `docs/03_io_http_reliability.md`：IO/网络/可靠性（超时、重试、日志）
- `docs/04_async_agent.md`：asyncio 心智模型 + agent loop 设计

### 质量检查（可选但推荐）

```bash
uv run ruff check .
uv run mypy .
uv run pytest -q
```

### 备份说明

- 原有 `script.py` 已原样备份到 `archive/script.py`。

