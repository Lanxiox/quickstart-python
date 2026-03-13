from __future__ import annotations

"""
02 OOP / 类型系统 / 校验：

- 练习如何把“LLM / Agent 世界里的对象”变成**有类型的 Python 对象**：
  - 使用 `@dataclass` 表达轻量不可变事件（`frozen=True` + `slots=True`）
  - 使用 `typing.Protocol` 抽象接口，解耦“使用方”和“实现方”
  - 使用 `pydantic.BaseModel` 建模 Message / ToolCall / ToolResult
  - 理解 `Field` 的约束（这里用正则约束 `role` 字段）

这些知识在写“LLM 调用工具 / 结构化输出解析”时会一直用到。
"""

from dataclasses import dataclass
from typing import Any, Protocol, TypeVar

from pydantic import BaseModel, Field


@dataclass(frozen=True, slots=True)
class Event:
    """
    一个“领域事件”的最小抽象：

    - frozen=True：实例创建后不可修改（更安全，也更像“事件”快照）
    - slots=True：减少内存占用，加快属性访问（适合高频小对象）
    """

    kind: str
    payload: dict[str, Any]


class Renderer(Protocol):
    """
    Protocol 是“结构子类型”：只要某个对象有 render(self, Event) -> str 方法，
    它就**被认为实现了** Renderer，而不需要显式继承。

    好处：调用方只依赖“能力”，而不是具体类名。
    """

    def render(self, event: Event) -> str: ...


class SimpleRenderer:
    """一个最简单的实现类，用来演示 Protocol 的使用。"""

    def render(self, event: Event) -> str:
        # 把 payload 的 key 排序后拼接成字符串，保证输出顺序稳定
        keys = ", ".join(sorted(event.payload.keys()))
        return f"{event.kind}({keys})"


T = TypeVar("T")


class Box(BaseModel):
    """
    一个非常宽松的“盒子”模型：
    - 这里只是演示 pydantic 的用法，所以 value 用 Any 表示“可以是任意类型”
    - 在真实项目里，通常会为 value 指定更严格的泛型类型约束
    """

    value: Any


class Message(BaseModel):
    """
    抽象一条对话消息：
    - role：用正则约束成有限集合（system/user/assistant/tool）
    - content：纯文本内容
    """

    role: str = Field(pattern="^(system|user|assistant|tool)$")
    content: str


class ToolCall(BaseModel):
    """一次“调用工具”的请求。"""

    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class ToolResult(BaseModel):
    """工具执行完之后的结果。"""

    name: str
    ok: bool
    output: str


def ensure_renderer(r: Renderer) -> Renderer:
    """
    接受任何实现了 Renderer 协议的对象。

    在类型层面，IDE / mypy 会检查你传入的对象是否有正确的 `render` 方法签名。
    """

    return r


def main() -> None:
    """
    自测入口：

    - 构造一个 Event，并用 SimpleRenderer 渲染，检查输出字符串格式
    - 构造 Message / ToolCall / ToolResult，检查 pydantic 的校验和序列化
    - 演示 Box 可以包住任意类型的 value
    """

    r = ensure_renderer(SimpleRenderer())
    e = Event(kind="write_file", payload={"path": "x.txt", "bytes": 12})
    assert r.render(e) == "write_file(bytes, path)"

    m = Message(role="user", content="hello")
    assert m.model_dump() == {"role": "user", "content": "hello"}

    tc = ToolCall(name="add", arguments={"a": 1, "b": 2})
    tr = ToolResult(name="add", ok=True, output="3")
    assert tc.name == "add"
    assert tr.ok is True

    b = Box(value={"k": [1, 2, 3]})
    assert isinstance(b.value, dict)

    print("02_oop_and_types: PASS")


if __name__ == "__main__":
    main()

