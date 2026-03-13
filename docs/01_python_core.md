# 01 Python Core

对应脚本：`lessons/01_python_core.py`

## 学习目标

- 写出**可测试/可复用**的函数（输入/输出清晰）
- 熟悉推导式、字典计数、排序 key 等常用写法
- 理解迭代器/生成器、异常处理、上下文管理器

## 关键点

- **数据清洗**：把“脏输入”变成结构化的 list/dict
- **可预测输出**：排序规则固定（例如按 \(-count, word\)）
- **生成器**：用 `yield` 实现流式处理（`chunked`）
- **异常边界**：用 `try/except` 把失败变成 `None` 或明确的错误
- **上下文管理器**：`contextlib.contextmanager` 用于资源/作用域管理

## 运行方式

```bash
uv run python lessons/01_python_core.py
```

