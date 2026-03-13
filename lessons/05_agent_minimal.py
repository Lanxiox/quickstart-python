from __future__ import annotations

"""
05 最小 Agent 循环：

- 模拟“LLM 选择一个工具并执行”的典型流程，但不依赖真实模型和 API Key。
- 关键概念：
  - `Action`：结构化动作，类似 OpenAI 等 API 的 tool call
  - `ToolRegistry`：工具注册表，负责 name → 函数 的映射与调用
  - `rule_model`：用规则模拟“模型决策”，保证可重复、可测试
  - `sandbox_files/`：简易文件沙盒，防止随意读写磁盘
"""

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from pydantic import BaseModel, Field, ValidationError


class Action(BaseModel):
    """结构化的“动作”，和 LLM 的工具调用结构非常相似。"""

    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class StepResult(BaseModel):
    """一次工具调用之后的结果。"""

    ok: bool
    output: str


ToolFn = Callable[[dict[str, Any]], StepResult]


@dataclass(slots=True)
class Tool:
    """把“工具名 + 实现函数”打包在一起，便于注册和调度。"""

    name: str
    fn: ToolFn


class ToolRegistry:
    """
    工具注册表：

    - register：注册一个新的工具
    - call：根据 Action.name 找到工具并执行
    """

    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"duplicate tool: {tool.name}")
        self._tools[tool.name] = tool

    def call(self, action: Action) -> StepResult:
        tool = self._tools.get(action.name)
        if tool is None:
            return StepResult(ok=False, output=f"unknown tool: {action.name}")
        return tool.fn(action.arguments)

    @property
    def names(self) -> list[str]:
        return sorted(self._tools.keys())


SANDBOX_DIR = Path("sandbox_files")


def tool_add(args: dict[str, Any]) -> StepResult:
    """演示一个最简单的“计算工具”：把 a + b 的结果以字符串形式返回。"""

    try:
        a = int(args["a"])
        b = int(args["b"])
    except Exception as e:  # noqa: BLE001 - demo tool boundary
        return StepResult(ok=False, output=f"bad args: {e}")
    return StepResult(ok=True, output=str(a + b))


def _safe_path(rel_path: str) -> Path:
    """
    把相对路径限制在 SANDBOX_DIR 目录下，避免读写到项目以外的地方。

    - 先用 resolve() 计算绝对路径
    - 检查该路径是否在 SANDBOX_DIR 的子树里
    """

    p = (SANDBOX_DIR / rel_path).resolve()
    root = SANDBOX_DIR.resolve()
    if root not in p.parents and p != root:
        raise ValueError("path escapes sandbox_files/")
    return p


def tool_write_text(args: dict[str, Any]) -> StepResult:
    """在沙盒目录里写入一个文本文件。"""

    try:
        path = _safe_path(str(args["path"]))
        text = str(args.get("text", ""))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return StepResult(ok=True, output=f"wrote {path.relative_to(Path.cwd()).as_posix()}")
    except Exception as e:  # noqa: BLE001
        return StepResult(ok=False, output=f"write failed: {e}")


def tool_read_text(args: dict[str, Any]) -> StepResult:
    """从沙盒目录里读取一个文本文件。"""

    try:
        path = _safe_path(str(args["path"]))
        text = path.read_text(encoding="utf-8")
        return StepResult(ok=True, output=text)
    except Exception as e:  # noqa: BLE001
        return StepResult(ok=False, output=f"read failed: {e}")


def rule_model(message: str) -> Action:
    """
    用极其简单的规则把“用户输入语句”映射为 Action。

    - 真实项目里这个部分会被 LLM 代替
    - 这里用 if/startswith 保证：同样的输入 → 同样的 Action（可测试）
    """

    m = message.strip()
    if m.startswith("add "):
        # "add 1 2"
        parts = m.split()
        if len(parts) == 3:
            return Action(name="add", arguments={"a": parts[1], "b": parts[2]})
        return Action(name="add", arguments={})

    if m.startswith("write "):
        # "write note.txt hello"
        _, rest = m.split(" ", 1)
        path, _, text = rest.partition(" ")
        return Action(name="write_text", arguments={"path": path, "text": text})

    if m.startswith("read "):
        # "read note.txt"
        _, path = m.split(" ", 1)
        return Action(name="read_text", arguments={"path": path})

    return Action(name="unknown", arguments={"message": m})


def agent_loop(user_messages: list[str], registry: ToolRegistry) -> list[tuple[Action, StepResult]]:
    """
    最小 Agent 循环：

    - 逐条读取 user_messages
    - 交给 rule_model 生成 Action
    - 交给 ToolRegistry 执行，并把 Action 与结果一起记录下来
    """

    trace: list[tuple[Action, StepResult]] = []
    for msg in user_messages:
        try:
            action = rule_model(msg)
        except ValidationError as e:
            trace.append(
                (Action(name="invalid", arguments={}), StepResult(ok=False, output=str(e)))
            )
            continue
        result = registry.call(action)
        trace.append((action, result))
    return trace


def main() -> None:
    """
    演示一个完整的“多轮工具调用对话”流程：

    1. 准备工具注册表并注册 add / write_text / read_text
    2. 构造几条用户消息：先计算、再写文件、再读文件、最后发一条未知命令
    3. 跑 agent_loop，得到每一步的 Action + Result 轨迹
    4. 用 assert 做最小回归校验，然后把轨迹以 JSON 形式打印出来
    """

    SANDBOX_DIR.mkdir(exist_ok=True)

    reg = ToolRegistry()
    reg.register(Tool(name="add", fn=tool_add))
    reg.register(Tool(name="write_text", fn=tool_write_text))
    reg.register(Tool(name="read_text", fn=tool_read_text))

    msgs = ["add 2 3", "write note.txt hello-agent", "read note.txt", "unknown cmd"]
    trace = agent_loop(msgs, reg)

    # Minimal expectations (kept stable for tests)
    assert trace[0][1].output == "5"
    assert trace[2][1].output == "hello-agent"
    assert trace[3][1].ok is False

    summary = [
        {"action": t[0].model_dump(), "result": t[1].model_dump()} for t in trace
    ]
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("05_agent_minimal: PASS")


if __name__ == "__main__":
    main()


