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

---

## 语法细节拆解

### 1. 函数与类型标注

```python
def normalize_words(text: str) -> list[str]:
    ...
```

- `text: str`：参数类型是字符串
- `-> list[str]`：返回值是“字符串列表”
- 这类标注不会改变运行行为，但 IDE 与 `mypy` 可以用它来做检查。

**小练习：** 自己写一个 `only_digits(text: str) -> str`，只保留数字字符。

### 2. 字典计数与 `dict.get`

```python
counts[w] = counts.get(w, 0) + 1
```

- `counts.get(w, 0)`：如果 `w` 还没出现过，返回默认值 0
- 比 `if w in counts: ... else: ...` 更简洁，也更常见。

**小练习：** 修改逻辑，让它忽略长度为 1 的单字符单词。

### 3. `sorted` 的 `key` 函数

```python
sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
```

- `kv[1]` 是频次，加负号表示“降序”
- `kv[0]` 是单词本身，用来打破平局，保证输出顺序稳定

稳定、可预测的输出是**写测试**的基础。

### 4. 生成器与 `yield`

`chunked` 是一个典型的生成器函数：

- 函数体包含 `yield`，调用时不会立刻返回所有结果；
- 每次迭代到 `yield` 时“产出”一块数据。

在处理长对话、日志流、数据流时，这种模式非常常见。

### 5. `try/except` 异常边界

`safe_div` 把“除零”这样的运行时错误变成一个可控的返回值 `None`。

真实工程里，你会把“容易出错的一小块逻辑”包进 `try/except`，并在 except 分支里：

- 记录日志
- 返回一个约定好的错误对象
- 或者重新抛出一个带有更多上下文的信息的异常

---

## 建议的学习方式

1. 打开 `lessons/01_python_core.py`，对照本文件逐行阅读。
2. 每看完一个函数，就按“**修改 + 新写一个变体 + 加 assert**”的节奏练习。
3. 运行：

```bash
uv run python lessons/01_python_core.py
```

直到你可以不用看文档，也能写出类似风格的函数和测试断言为止。

