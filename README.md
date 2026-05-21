# quanttide-knowl-toolkit

量潮知识工程工具箱 mono-repo。

## 包清单

| 包 | 路径 | 描述 |
|----|------|------|
| `quanttide-knowl` | [`packages/python/`](packages/python/) | 知识工程 Python SDK — 数据模型与加载器 |

## 开发

本仓库使用 [`uv`](https://docs.astral.sh/uv/) 管理 Python 包。

```shell
# 进入 Python 子包
cd packages/python

# 安装依赖
uv sync

# 运行测试
uv run pytest
```

## 许可

Apache 2.0
