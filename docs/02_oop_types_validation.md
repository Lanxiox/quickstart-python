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

