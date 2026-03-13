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

---

## 更细一点的 asyncio 心智模型

可以先把协程想象成“会主动让路的函数”：

- `async def` 定义协程函数
- 调用时不会立刻执行完，而是返回一个“任务对象”
- `await` 则表示“在这里等这个任务完成，再继续往下跑”

在 `04_async_concurrency.py` 里：

- `fetch_one`：在信号量控制下发起一次 HTTP 请求
- `run_all`：统一调度一堆 `fetch_one`，并用 `TaskGroup` 管理它们

**练习：**

- 把 `jobs` 的数量扩展到 10 个，观察串行和并发时间差异。

---

## 最小 Agent Loop 分层拆解

对应 `05_agent_minimal.py`，可以按“自上而下”这么理解：

1. **工具层（Tool / ToolRegistry）**

   - `Tool`：一个工具 = 名字 + 函数
   - `ToolRegistry`：负责 name → Tool 的映射和调用

2. **动作层（Action / StepResult）**

   - `Action`：描述“要调用哪个工具、携带什么参数”
   - `StepResult`：工具执行之后的统一返回格式

3. **决策层（rule_model）**

   - 输入：一行用户文本
   - 输出：一个 `Action`
   - 在真实系统里，这部分会是 LLM 的输出；这里用规则替代，方便测试

4. **循环层（agent_loop）**

   - 负责“读用户消息 → 交给决策层 → 交给工具层 → 记录轨迹”

**练习：**

- 增加一个新工具，比如 `echo`，把传入的文本原样返回，并支持命令格式：`echo something here`。

---

## 沙盒文件系统的安全边界

`sandbox_files/` 目录用来演示：

- Agent 可以“读写文件”，但只能在一个受限目录内操作；
- 通过 `_safe_path` 函数防止路径逃逸（例如 `../../etc/passwd`）。

以后你在做更复杂的 Agent 项目时，可以复用这种“沙盒 + 工具”的设计，而不用一上来就让 Agent 拿到整个真实文件系统权限。

