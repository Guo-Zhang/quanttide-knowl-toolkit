# CHANGELOG

## [v0.1.0] - 2026-05-21

### Added

- 数据模型：`Domain`、`Ontology`、`Instance`
- 三层层级结构：领域 → 本体 → 实例，通过 UUID 相互引用
- 字段类型对齐 base 库 `quanttide`（`IdField`、`NameField`、`LabelField`、`DescriptionField`）
- 100% 测试覆盖（含文档测试）
- CI：`verify-python.yml`（PR 自动测试）
- CI：`publish-python.yml`（tag 前缀 `knowl/` 触发 PyPI 发布）
