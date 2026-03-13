from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol, TypeVar

from pydantic import BaseModel, Field


@dataclass(frozen=True, slots=True)
class Event:
    kind: str
    payload: dict[str, Any]


class Renderer(Protocol):
    def render(self, event: Event) -> str: ...


class SimpleRenderer:
    def render(self, event: Event) -> str:
        keys = ", ".join(sorted(event.payload.keys()))
        return f"{event.kind}({keys})"


T = TypeVar("T")


class Box(BaseModel):
    value: Any


class Message(BaseModel):
    role: str = Field(pattern="^(system|user|assistant|tool)$")
    content: str


class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)


class ToolResult(BaseModel):
    name: str
    ok: bool
    output: str


def ensure_renderer(r: Renderer) -> Renderer:
    return r


def main() -> None:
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

