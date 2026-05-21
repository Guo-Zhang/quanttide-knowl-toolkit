# AGENTS

## 包信息

- **包名**: `quanttide-knowl`
- **语言**: Python 3.10+
- **包管理器**: uv
- **定位**: 知识工程工具箱

## 项目结构

```
├── src/
│   └── quanttide_knowl/    # 核心包
│       └── __init__.py
├── tests/
│   └── __init__.py
├── examples/
│   └── __init__.py
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── LICENSE
└── .gitignore
```

## 提交消息

- `feat:` — 新功能
- `chore:` — 版本号变更、配置更新
- `docs:` — 文档更新
- `fix:` — 修 bug

## 发布流程

1. **更新版本号** → 改 `pyproject.toml`，跑 `uv lock` 同步 lock 文件
2. **写 CHANGELOG** → 更新 `CHANGELOG.md`
3. **提交** → `chore: bump quanttide-knowl to vX.Y.Z`
4. **打 tag** → `python/vX.Y.Z`
5. **推送** → CI 自动发布到 PyPI

## 命名约定

- 包名（PyPI）: `quanttide-knowl`
- 导入名: `quanttide_knowl`
- 仓库 tag 前缀: `python/`
- 规则：tag 前缀按语言/框架命名（`python/`、`dart/`、`flutter/`），不按项目名。CI 触发条件统一按前缀匹配，与具体项目解耦。
