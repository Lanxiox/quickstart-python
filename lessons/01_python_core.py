# from __future__ import annotations

# """
# 01 核心语法练习：

# - 面向“LLM / Agent 日常处理文本”的小任务，练习：
#   - 类型标注（函数签名里的 `text: str -> list[str]`)
#   - 字符串处理、列表推导式、字典计数
#   - 迭代器 / 生成器（`Iterable` / `Iterator` / `yield`)
#   - 上下文管理器（`@contextmanager` 装饰器）
#   - 基本异常处理（`try/except`)

# 所有函数都**只做一件小事**，这样便于测试和复用。
# """

# from collections.abc import Iterable, Iterator
# from contextlib import contextmanager
# from typing import Callable


# def normalize_words(text: str) -> list[str]:
#     """
#     将文本拆分为规范化的单词列表。

#     Args:
#         text: 原始文本字符串

#     Returns:
#         规范化后的单词列表，仅包含小写字母和数字
#     """
#     cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in text) 
#     return [w for w in cleaned.split() if w]


# def word_counts(words: Iterable[str]) -> dict[str, int]:
#     """
#     统计单词出现的次数。

#     Args:
#         words: 单词列表 Iterable[str] 接受任何可迭代对象，可以是列表、元组、字典、生成器等

#     Returns:
#          dict[str, int]:返回一个字典，键是单词，值是出现的次数，默认值为0
#     """
#     counts: dict[str, int] = {}
#     for w in words:
#         counts[w] = counts.get(w, 0) + 1
#     return counts


# def top_k(counts: dict[str, int], k: int = 3) -> list[tuple[str, int]]:
#     """
#     从“词频字典”里取出前 k 个词及其频率。

#     - 这里的排序 key 是一个 **lambda 表达式**：
#       `key=lambda kv: (-kv[1], kv[0])`
#       - `kv[1]` 是频次，前面加负号表示“降序”
#       - `kv[0]` 是单词本身，用来在频次相同时按字母表排序
#     - Python 的 `sorted` 函数是稳定排序，配合 key 可以得到**可预测的结果**，
#       这对**写测试**非常重要。
#     """
#     return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
    

# def chunked(it: Iterable[int], *, size: int) -> Iterator[list[int]]:
#     """
#     把一个可迭代对象“按块切分”，每块最多 size 个元素。

#     - 参数：
#       - it：任意可迭代对象（这里只在类型上约束为 `Iterable[int]`）
#       - size：只能通过**关键字参数**传入（因为前面有 `*`）
#     - 返回：一个 **迭代器**（真正返回值在 `yield` 处产生）

#     这是一个典型的“生成器函数”：
#     - 只要函数体里出现了 `yield`，这个函数就不会一次性返回全部结果；
#     - 每次迭代到 `yield` 时返回一块数据，下一次迭代会从上次的位置继续执行。
#     """
#     if size <= 0:
#         raise ValueError("size must be > 0")
#     buf: list[int] = []
#     for x in it:
#         buf.append(x)
#         if len(buf) == size:
#             yield buf
#             buf = []
#     if buf:
#         yield buf


# @contextmanager
# def capture_prints() -> Iterator[tuple[list[str], Callable[..., None]]]:
#     """
#     一个简单的“假 print”上下文管理器，用来收集打印内容：

#     - `@contextmanager` 把一个生成器函数包装成上下文管理器；
#     - `yield` 之前的代码在 `with ... as ...` 进入时执行；
#     - `yield` 之后（如果有）的代码在 `with` 块退出时执行。

#     这里我们约定返回值类型为：
#     - 一个列表 `lines`：用来累积所有“打印”的字符串
#     - 一个函数 `_fake_print`：签名类似内置 `print`
#     """
#     lines: list[str] = []

#     def _fake_print(*args: object, sep: str = " ", end: str = "\n") -> None:
#         lines.append(sep.join(map(str, args)) + ("" if end == "" else end.rstrip("\n")))

#     yield lines, _fake_print


# def safe_div(a: float, b: float) -> float | None:
#     try:
#         return a / b
#     except ZeroDivisionError:
#         return None


# def main() -> None:
#     """
#     极简“自测入口”：

#     - 通过一系列 `assert` 来验证每个函数的行为是否符合预期；
#     - 如果某个断言失败，会抛出 `AssertionError`，方便你定位是哪一步出错；
#     - 如果全部通过，则打印一行 PASS 提示。

#     建议：
#     1. 修改输入文本、参数等，观察断言失败的情况；
#     2. 给每个函数再写一两组“极端情况”（空字符串、size 为 1 等）测试。
#     """
#     text = "Hello, hello! Agent tools: Tools, tools; and Python."
#     words = normalize_words(text)
#     counts = word_counts(words)
#     assert counts["hello"] == 2
#     assert counts["tools"] == 3
#     assert top_k(counts, 2) == [("tools", 3), ("hello", 2)]

#     assert list(chunked(range(7), size=3)) == [[0, 1, 2], [3, 4, 5], [6]]
#     assert safe_div(10, 2) == 5
#     assert safe_div(10, 0) is None

#     with capture_prints() as (out, p):
#         p("ok", 1)
#         p("ok", 2)
#     assert out == ["ok 1", "ok 2"]

#     print("01_python_core: PASS")


# if __name__ == "__main__":
#     main()

# Feature 数据
X = [[10, 3], [20, 3], [25, 3], [28, 2.5], [30, 2], [35, 2.5], [40, 2.5]]
y = [60, 85, 100, 120, 140, 145, 163]  # Label 数据
# 初始化参数
w = [0.0, 0.0, 0.0]  # w0, w1, w2
lr = 0.0001  # 学习率
num_iterations = 10000  # 迭代次数
# 梯度下降
for i in range(num_iterations):
    # 预测值
    y_pred = [w[0] + w[1] * x[0] + w[2] * x[1] for x in X]
    # 计算损失
    loss = sum((y_pred[j] - y[j]) ** 2 for j in range(len(y))) / len(y)
    # 计算梯度
    grad_w0 = 2 * sum(y_pred[j] - y[j] for j in range(len(y))) / len(y)
    grad_w1 = 2 * sum((y_pred[j] - y[j]) * X[j][0] for j in range(len(y))) / len(y)
    grad_w2 = 2 * sum((y_pred[j] - y[j]) * X[j][1] for j in range(len(y))) / len(y)
    # 更新参数
    w[0] -= lr * grad_w0
    w[1] -= lr * grad_w1
    w[2] -= lr * grad_w2
    # 打印损失
    if i % 100 == 0:
        print(f"Iteration {i}: Loss = {loss}")
# 输出最终参数
print(f"Final parameters: w0 = {w[0]}, w1 = {w[1]}, w2 = {w[2]}")