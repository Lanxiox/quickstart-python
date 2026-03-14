# 01 Python Core

对应脚本：`lessons/01_python_core.py`

## 学习目标

- 写出**可测试/可复用**的函数（输入/输出清晰）
- 熟悉推导式、字典计数、排序 key 等常用写法
- 理解迭代器/生成器、异常处理、上下文管理器

## 关键点

- **数据清洗**：把“脏输入”变成结构化的 list/dict
- **可预测输出**：排序规则固定（例如按 -count, word）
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

```
# 1、args:arguments 函数参数 function arguments
# 2、先for ch in text 遍历text字符串,然后判断每个字符是否为字母或数字,如果是，则转换为小写字母，否则替换为空格，然后join成一个字符串
# 2、ch.lower() if ch.isalnum() else " "：条件表达式，格式为：条件成立时候的表达式 if 条件 else 条件不成立时的表达式
# ch.isalnum()：判断字符是否为字母或数字
# 3、生成器表达式:(ch.lower() if ch.isalnum() else " " for ch in text)
# 是一种惰性求值的表达式，不会立即计算，而是等到需要时才计算
# 列表推导式和生成器表达式的区别：列表推导式 - 立即计算，占用更多内存
list_comp = [x * 2 for x in range(3)]  
# → [0, 2, 4]
# 内存中存储：[0, 2, 4]
# 生成器表达式 - 惰性计算，节省内存
gen_exp = (x * 2 for x in range(3))    
# → <generator object ...>
# 内存中只存储计算规则，不存储结果
# 格式为：条件成立时候的表达式 if 条件 else 条件不成立时的表达式 for 元素 in 可迭代对象
# 原写法（一行）
cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in text)

# 等价写法（循环展开）
cleaned = ""
for ch in text:
    if ch.isalnum():      # 是字母或数字
        cleaned += ch.lower()  # 转小写，追加
    else:
        cleaned += " "         # 追加空格
```

```
return [w for w in cleaned.split() if w]
[表达式 for 变量 in 数据源 if 条件]
cleaned = "hello  world  test  "

# 第1步：split()
words = cleaned.split()
# → ["hello", "world", "test"]
# 注意：已经没有空字符串了，split() 自动处理了

# 第2步：列表推导式遍历
[w for w in words if w]
# w="hello" → if "hello"(True) → 保留 "hello"
# w="world" → if "world"(True) → 保留 "world"
# w="test"  → if "test"(True)  → 保留 "test"

# 最终结果
# → ["hello", "world", "test"]
if ws是防御性编程
# 列表推导式（简洁）
[w for w in cleaned.split() if w]

# 等价的循环写法
result = []
for w in cleaned.split():
    if w:              # 非空
        result.append(w)
return result
```



### 2. 字典计数与 `dict.get`

```python
counts[w] = counts.get(w, 0) + 1
```

- `counts.get(w, 0)`：如果 `w` 还没出现过，返回默认值 0
- 比 `if w in counts: ... else: ...` 更简洁，也更常见。

**小练习：** 修改逻辑，让它忽略长度为 1 的单字符单词。

Python 标准库提供了更简洁的实现

from collections import Counter

def word_counts(words: Iterable[str]) -> dict[str, int]:

```
return dict(Counter(words))
```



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