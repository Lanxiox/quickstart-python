from __future__ import annotations

from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from typing import Callable


def normalize_words(text: str) -> list[str]:
    """Split text into lowercase words, stripping punctuation-ish characters."""
    cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in text)
    return [w for w in cleaned.split() if w]


def word_counts(words: Iterable[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def top_k(counts: dict[str, int], k: int = 3) -> list[tuple[str, int]]:
    # sort by (-count, word) for stable, testable output
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:k]


def chunked(it: Iterable[int], *, size: int) -> Iterator[list[int]]:
    """A small generator that yields fixed-size chunks."""
    if size <= 0:
        raise ValueError("size must be > 0")
    buf: list[int] = []
    for x in it:
        buf.append(x)
        if len(buf) == size:
            yield buf
            buf = []
    if buf:
        yield buf


@contextmanager
def capture_prints() -> Iterator[tuple[list[str], Callable[..., None]]]:
    """Collect printed lines without touching global sys.stdout."""
    lines: list[str] = []

    def _fake_print(*args: object, sep: str = " ", end: str = "\n") -> None:
        lines.append(sep.join(map(str, args)) + ("" if end == "" else end.rstrip("\n")))

    yield lines, _fake_print


def safe_div(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None


def main() -> None:
    text = "Hello, hello! Agent tools: Tools, tools; and Python."
    words = normalize_words(text)
    counts = word_counts(words)
    assert counts["hello"] == 2
    assert counts["tools"] == 3
    assert top_k(counts, 2) == [("tools", 3), ("hello", 2)]

    assert list(chunked(range(7), size=3)) == [[0, 1, 2], [3, 4, 5], [6]]
    assert safe_div(10, 2) == 5
    assert safe_div(10, 0) is None

    with capture_prints() as (out, p):
        p("ok", 1)
        p("ok", 2)
    assert out == ["ok 1", "ok 2"]

    print("01_python_core: PASS")


if __name__ == "__main__":
    main()

