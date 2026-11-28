# pyside-quasar 1.0.0 · 封版交接（15:02 史料）

> 🆕 **现行校准（2026-11-28 · 全生态补齐）**：CSA 新指令「对标 Quasar 框架全生态，
> 创建、补齐 pyside-quasar 全部组件」覆盖下方 15:02「真实资产封版 / 后续不再维护」旧结论。
> 现行事实以 `docs/CATALOG.md`、`parity/quasar_catalog.json`、`scripts/check_catalog.py`
> 与当前磁盘源码为准：上游 **156** 条 / 适用域 **146** / 面外 **10** / 零悬空，
> signature `598b1ee077093246…`；顶层 **185** 个公开名 100% 可解析；
> **8 道宪法门 + 11 项台账机检 + 154 passed + ruff 全净**。
> 版本元数据仍 `1.0.0`，**未 commit / push / tag / PyPI / 站点**，发布全归 CSA。
> 下方全文为 15:02 封版时点的史料，**不回改、不作为现行口径**。
>
> ---
>
> 本库于 2026-11-28 一次性封版 1.0.0，**后续不再维护**。全部注意力转投 pyside-nova。
> 本文为只读交接锚点；如需改动须 CSA 明确授权并重新立项。

## 封版事实（磁盘唯一源）

- **版本**：`pyproject.toml` = `1.0.0`；运行时 `pyside_quasar.__version__` = `1.0.0`（本地 editable 安装一致）。
- **API 面**：顶层 `__init__.py::__all__` 45 项，`get_available_components()` 100% True、零空壳。
- **组件真实实现**：L0 基建 8 · L1 基础 11 · L2 容器 7 · 反馈 2（含枚举/辅助类共 45 导出名）。
- **技术栈**：PySide6 QtWidgets + 纯 QPainter，Zero QSS（唯一白名单见 `AI_CONSTITUTION.md`）。
- **主题**：`theme_manager` 单一源，12 语义 token + 11 品牌色，明暗双主题。

## 三道质量闸（可复跑）

```bash
python scripts/check_constitution.py   # 六道宪法门 → PASS (6/6)
pytest -q                              # 29 passed（QT_QPA_PLATFORM=offscreen）
ruff check src/ tests/ scripts/        # All checks passed!
import-linter lint                     # 3 契约 KEPT（需 PYTHONPATH=src）
mkdocs build --strict                  # EXIT=0
python -m build                        # sdist + wheel 1.0.0
```

CI（`.github/workflows/ci.yml`）每次 push 自动跑宪法门 + pytest + ruff + import-linter；
`docs.yml` 构建文档；`release.yml` 在 `v*` tag 触发构建并校验 tag==version。

## 已知边界与遗留

- **未实现**（不在 API 面）：L3 数据层（Table/Select/ListView/TreeView）、layouts、
  templates、state/i18n/events 空壳模块。源码保留空文件但未导出——`0` = 未纳入，非已覆盖。
- **已知环境噪音**：Badge 析构时 Qt 输出 `AttributeError: Slot 'Badge::' not found`
  到 stderr，不影响测试与运行，来自 Qt 元对象系统内部，无对应源码，封版不修。
- **gen_tree.py**：遗留的 `__init__.py` 自动生成器，会覆盖手工导出链。**不要再运行它**
  （已由手工 `__init__.py` 取代）。
- **examples/**：遗留 Demo 目录，未纳入封版质量闸，仅作参考。

## 与 pyside-nova 的关系

姊妹项目，同为 Inspired by Quasar，技术栈不同（QtWidgets vs QtQuick/QML）。
文案统一用 Inspired by，禁 fork/port 表述。pyside-nova 是后续唯一投入方向。

## 发布状态

本库 commit / tag / PyPI 动作**全归 CSA**。封版交付仅留工作树，小诺不代发布。
