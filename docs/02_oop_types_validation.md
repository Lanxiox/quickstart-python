# 02 OOP / Types / Validation

对应脚本：`lessons/02_oop_and_types.py`

## 学习目标

- 用 `dataclasses` 表达**轻量不可变事件**（更像领域对象）
- 用 `typing.Protocol` 定义“行为接口”（解耦实现）
- 用 `pydantic` 建模 **Message / ToolCall / ToolResult**（贴近 LLM 的结构化输出）

## 关键点

- **组合优先**：很多时候不需要复杂继承，用数据模型 + 小接口就够
- **Protocol**：让函数依赖“能力”而不是具体类
- **pydantic**：
  - 字段约束（例：`role` 的正则）
  - `.model_dump()` 便于日志/落盘/测试对比

## 运行方式

```bash
uv run python lessons/02_oop_and_types.py
```

---

## dataclass：轻量不可变对象

`Event` 的定义：

```python
@dataclass(frozen=True, slots=True)
class Event:
    kind: str
    payload: dict[str, Any]
```

- `frozen=True`：创建之后不能修改属性，更接近“事件快照”的语义
- `slots=True`：用 `__slots__` 节省内存、加快属性访问
- 这特别适合高频的小对象（日志事件、消息片段等）。

**练习：**

- 为 `Event` 增加一个 `created_at: float` 字段（时间戳），并在 `main` 中使用。

---

## Protocol：只关心“行为”，不关心“长什么样”

```python
class Renderer(Protocol):
    def render(self, event: Event) -> str: ...
```

- 任何类只要实现了 `render(self, Event) -> str`，就**被视为** Renderer
- 不需要显式写 `class X(Renderer)` 继承

好处：调用方只依赖“render 这个能力”，而不是具体类名，实现可以轻松替换（比如从调试版换成生产版）。

**练习：**

- 再写一个 `JsonRenderer`，把 `event.payload` 按 JSON 格式输出；在 `main` 中试着替换 `SimpleRenderer`。

---

## pydantic：为 LLM 结构化输出“上钢筋”

典型模型：

```python
class Message(BaseModel):
    role: str = Field(pattern="^(system|user|assistant|tool)$")
    content: str
```

- 约束 `role` 只能是 4 种角色之一；否则会抛出 `ValidationError`
- 通过 `.model_dump()` 可以得到一个普通的 `dict`，方便序列化、打印、比对

**练习：**

- 在 `Message` 里增加一个可选字段 `name: str | None = None`，用于区分不同的 tool 名称。

---

## Box：Any 与泛型的取舍

当前实现里：

```python
class Box(BaseModel):
    value: Any
```

- 这里只是演示“模型可以包住任何东西”
- 实际工程里更推荐配合 `TypeVar` 写成泛型，例如 `Box[T]`，这样类型信息不会丢。

**思考：**

- 如果把 `value: Any` 改成 `value: dict[str, int]`，对你后续的使用会有什么影响？

---

## 使用建议

1. 打开 `lessons/02_oop_and_types.py`，对照本文件逐段理解注释。
2. 至少完成上面提到的 3 个“小练习”：
   - 为 `Event` 增字段
   - 实现一个新的 Renderer
   - 扩展 `Message` 模型
3. 用 `uv run python lessons/02_oop_and_types.py` 保证断言依然全部通过。

