# Changelog
所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 和 PEP440 版本规范。

## [0.2.1] - 2026-11-05
### 🐛 Fixes
- 修正 README 文档链接与描述
- 修正README_ZH.md为README_zh.md

### 📦 Build & CI
- 打包脚本优化，提升dist目录清理容错性

---

## [0.2.0] - 2026-11-05
### ✨ Features
- 对齐 Quasar Material Design 基础组件
- 全部组件基于 QPainter 自绘，Zero QSS
- 内置亮色/暗色主题引擎，支持自定义品牌色
- 完整类型注解，IDE 静态提示友好
- 基础组件：QBtn、QInput、QCard、QRow/QCol、QDialog、QProgress、QBadge、QTabs、QDrawer、QToolbar、QToast、QNotify

### 📦 Build & CI
- 支持 `pyproject.toml` 现代打包
- TestPyPI 预发布验证链路打通
- 提供 PowerShell 一键打包上传脚本

### 📝 Docs
- 企业版 README 文档
- quickstart、theme、icon 配套文档
- examples 目录提供业务 Demo

---

## [0.2.0b1] - 2026-11-04
### 🧪 Pre-release
- 首个 Beta 预发布版本，上传 TestPyPI
- 基础渲染框架验证完成
- 组件原型实现，接口仍可能微调
