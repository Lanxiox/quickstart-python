# uv 基础与常用命令

本项目使用 `uv` 管理：

- Python 解释器版本（`requires-python` / `.python-version`）
- 项目虚拟环境（`.venv/`）
- 依赖与锁文件（`pyproject.toml` + `uv.lock`）

## 常用命令

- 创建/重建虚拟环境：

```bash
uv venv --python 3.12
```

- 安装/同步依赖（使用锁文件）：

```bash
uv sync
```

- 添加依赖：

```bash
uv add httpx pydantic rich
uv add --dev ruff mypy pytest
```

- 运行脚本（不需要 `source .venv/bin/activate`）：

```bash
uv run python lessons/01_python_core.py
```

## 常见坑

- **不要混用多个 venv**：项目内只认 `.venv/`，重建时直接删掉 `.venv` 再 `uv venv`。
- **网络不可用/受限**：依赖下载阶段需要访问包索引；本项目的练习脚本运行不依赖外网（HTTP 用 mock transport）。

