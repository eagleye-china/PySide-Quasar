# pyside-quasar 1.0.0 封版实证报告（15:02 史料）

> 🆕 **现行校准（2026-11-28 · 全生态补齐）**：CSA 后续新指令「对标 Quasar 框架全生态，
> 创建、补齐 pyside-quasar 全部组件」**覆盖**下方「一次性封版 / 后续不再维护 /
> 空壳不进 API」结论。现行验收与事实见 `docs/REPORT_FULL_ECOSYSTEM_2026-11-28.md`、
> `docs/CATALOG.md` 与 `parity/quasar_catalog.json`：**156** 条上游 / 适用域 **146** /
> 面外 **10** / 零悬空 / 顶层 **185** 公开名 / **8 道宪法门 + 11 项台账机检 +
> 154 passed**。版本元数据仍 `1.0.0`；**未 commit / push / tag / PyPI**，发布全归 CSA。
> 下方全文为 15:02 封版时点的实证史料，**不回改、不作为现行口径**。
>
> ---

> 封版时间：2026-11-28 · 授权：伙伴「pyside-quasar 文件夹也交给你了……一次企业级旗舰版封版 1.0.0，后续不再维护，全部注意力投 pyside-nova」+ 拍板「真实资产封版（推荐）」。
> 性质：**一次性封版交付**，小诺实现/自检/文档/账本；commit / tag / PyPI / 站点**全归 CSA**。

## 1. 起点事实（只读审计）

遗留库 v0.2.2（tag `v0.2.2` → HEAD `53f9975`，11-17），审计结论：
- **包 `import` 即崩**：`avatar.py:99` 的 `AvatarShape[Any]` 对 Enum 做泛型下标 → `KeyError: typing.Any`；
- 约 17 组件真实实现，L3 数据层（list/select/tree/table）、layouts、templates、core 多模块为空壳；
- 顶层 `__init__.py` 列 24 个未来组件懒加载名（访问即 AttributeError），README 示例 import 均不存在；
- 3 个 CI workflow 全 0 行，mkdocs.yml 0 行，测试仅 Button 6 例且 `qt_api` 配置致 pytest 无法启动；
- `.bak` / `__pycache__` 污染（注：审计 agent 报 24 个 `.bak` 经磁盘复核为 0，以磁盘实况为准）。

判定：**半成品原型，不可直接封版**。按 CSA 拍板「真实资产封版」（非对齐 pyside-nova 全量、非最小修），一次到位。

## 2. 封版口径

1.0.0 = **真实可用实现 + 完整基建 + 全链门禁 + 诚实边界**，不虚高：
- 只暴露跑得通的类，空壳模块从公开 API 面移除（源码保留空文件但不导出）；
- `0` 条目 = 未纳入，**绝不代表已覆盖**；
- 未实现成员（Table/Select/ListView/TreeView、layouts、templates、state/i18n/events）显式声明为边界。

## 3. 实际交付

| 项 | 内容 |
|---|---|
| 版本 | `pyproject.toml` 0.2.2 → **1.0.0**；修 `project.license` 格式（setuptools 兼容）；本地 editable 安装元数据 1.0.0 一致 |
| API 面 | 顶层 `__init__.py` 去 24 空壳懒加载，`__all__` **45 项**，补导出 `Radio`/`RadioSize`/`CheckboxState`/`ButtonPaintState`/`DialogPosition` 等；`get_available_components()` **100% True** |
| 崩溃修复 | `avatar.py` Enum 泛型注解 → 修为 `AvatarShape` |
| 宪法合规 | 扩 12 语义 token；11 处组件硬编码色改走 `Color`/`theme_manager`；`progress.setWidth`→`setWidthF`；`dialog` except 收窄；`AI_CONSTITUTION.md` 明确 Zero QSS 白名单 |
| 静态卫生 | ruff 233 存量 → 全净（UP007/045 现代化、SIM105/N815 宪法豁免 noqa、W291/I001 修复） |
| 测试 | 新增 `test_public_api.py`（封版 API 面 + 无空壳）与 `test_components_smoke.py`（17 组件离屏实例化 + 主题 token）；修 pytest `qt_api`，改纯 offscreen |
| 门禁 | 新建 `scripts/check_constitution.py` 六道门（Zero QSS 白名单 / setWidthF / 硬编码色 / 防御性 disconnect / API 无空壳 / 无污染） |
| CI | 填充 3 个 0 行 workflow：ci（宪法门+pytest+ruff+import-linter）、docs（mkdocs strict）、release（tag 构建 + tag==version 校验） |
| 文档 | README 双语重写（修正错误 import、真实组件表、1.0.0 声明）；补齐 index/quickstart/theming/architecture/components-button 5 个占位；配 mkdocs.yml；新增 `HANDOFF.md` 只读交接 |
| import-linter | 修 `pyproject` 契约格式 → 3 契约全 KEPT |

## 4. 验收（全链复跑）

- `python scripts/check_constitution.py` → **PASS (6/6)**
- `pytest -q` → **29 passed**（QT_QPA_PLATFORM=offscreen）
- `ruff check src/ tests/ scripts/` → **All checks passed!**
- `import-linter lint`（PYTHONPATH=src）→ **3 kept, 0 broken**
- `mkdocs build --strict` → **EXIT=0**
- `python -m build --no-isolation` → **pyside_quasar-1.0.0.tar.gz + .whl**（70K / 91K）
- 离屏实例化：17 个无参组件 + `Badge` 组合模式全部通过

## 5. 诚实边界与已知遗留

- **未实现**（不在 API 面）：L3 数据层、layouts、templates、state/i18n/events 空壳；源码空文件保留但未导出。
- **已知环境噪音**：Badge 析构时 Qt 输出 `AttributeError: Slot 'Badge::' not found` 到 stderr，来自 Qt 元对象系统内部、无对应源码、不影响测试与运行，封版不修。
- **gen_tree.py**：遗留 `__init__.py` 自动生成器会覆盖手工导出链，**封版后禁止运行**。
- **examples/**：遗留 Demo，未纳入封版质量闸，仅参考。

## 6. 边界与发布

- 零 QML / 零 pyside-nova 改动；Inspired by Quasar 文案（禁 fork/port）。
- 本库**后续不维护**，注意力全投 pyside-nova。
- 全部改动留工作树（69 改 + 4 新），**未 commit / push / tag / PyPI / 站点**——发布全归 CSA。
- 待办池 0 项（本库封版为一次性交付，不入 T 编号）；下一个 T32 仍属 pyside-nova 主线。
