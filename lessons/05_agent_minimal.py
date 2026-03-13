from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from pydantic import BaseModel, Field, ValidationError


class Action(BaseModel):
    """Structured action, similar to an LLM tool call."""

    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class StepResult(BaseModel):
    ok: bool
    output: str


ToolFn = Callable[[dict[str, Any]], StepResult]


@dataclass(slots=True)
class Tool:
    name: str
    fn: ToolFn


class ToolRegistry:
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
    try:
        a = int(args["a"])
        b = int(args["b"])
    except Exception as e:  # noqa: BLE001 - demo tool boundary
        return StepResult(ok=False, output=f"bad args: {e}")
    return StepResult(ok=True, output=str(a + b))


def _safe_path(rel_path: str) -> Path:
    p = (SANDBOX_DIR / rel_path).resolve()
    root = SANDBOX_DIR.resolve()
    if root not in p.parents and p != root:
        raise ValueError("path escapes sandbox_files/")
    return p


def tool_write_text(args: dict[str, Any]) -> StepResult:
    try:
        path = _safe_path(str(args["path"]))
        text = str(args.get("text", ""))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return StepResult(ok=True, output=f"wrote {path.relative_to(Path.cwd()).as_posix()}")
    except Exception as e:  # noqa: BLE001
        return StepResult(ok=False, output=f"write failed: {e}")


def tool_read_text(args: dict[str, Any]) -> StepResult:
    try:
        path = _safe_path(str(args["path"]))
        text = path.read_text(encoding="utf-8")
        return StepResult(ok=True, output=text)
    except Exception as e:  # noqa: BLE001
        return StepResult(ok=False, output=f"read failed: {e}")


def rule_model(message: str) -> Action:
    """
    A deterministic "model" that routes to tools based on simple rules.
    This keeps the lesson reproducible and testable without any API keys.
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

