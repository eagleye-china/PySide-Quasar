# Changelog
所有版本变更记录，遵循 [Semantic Versioning](https://semver.org/) 和 PEP440 版本规范。

## [Unreleased] - 2026-11-28 — Quasar 全生态补齐 ⭐ 现行口径

> CSA 新指令「对标 Quasar 框架全生态，创建、补齐 pyside-quasar 全部组件」覆盖 15:02
> 「真实资产封版 / 后续不再维护」旧结论。版本元数据仍 `1.0.0`，升版归 CSA。

### ✨ 全生态法源链
- 唯一上游清单 = `../pyside-nova/upstream/manifest-2.35.5.json`（**156 条**：123 组件 / 13 指令 / 20 插件）；
  唯一手写规则 = `parity/catalog_rules.json`（`status: ratified`、6 种 disposition、L1~L6）。
- 新增 `scripts/gen_catalog.py`（脚本计数、`--check` 幂等、sha256 签名封印逐条 disposition），
  生成 `parity/quasar_catalog.json` + `docs/CATALOG.md`；**零悬空**、适用域 146 / 面外 10，
  signature `598b1ee077093246…`。
- 新增 `scripts/check_catalog.py`（**11 项**法源链机检：版本三源一致 / 关系声明 / 156 条 /
  零悬空 / signature 重算 / qt_class 顶层可解析 / 生成器幂等）。

### ✨ 全部组件补齐
- 新建 `core/base/painted.py`：`PaintSpec` + `QuasarPainted` 参数化自绘引擎
  （真实 `paintEvent`、theme token 联动、clicked/toggled/valueChanged/removed 信号）。
- 补齐 L1 显示 / 输入 / 按钮族、L2 容器 / 导航 / 序列族、L3 数据族、L4 反馈族、
  **13 个 Vue 指令**（Qt `installEventFilter` 等价承载）、**13 个真实 QObject 服务**、
  layouts / templates / L0 基建空壳。
- `Table` / `TableModel` / `TableDelegate` 由 0 字节空壳改为真实
  `QAbstractTableModel` + `QTableView` + `QStyledItemDelegate` 组合。
- 23 个 `QSpinner*` 变体归纳为 `Spinner` + `SpinnerType` 枚举，不造 23 个空壳。
- 顶层 `__all__` **45 → 185** 个公开名，`get_available_components()` 100% 可解析。
- 删除 5 个 0~14B 死空壳（`collapse.py` / `drawer.py` / `grid.py` / `chip.py` / `slider.py`），
  其语义已由新模块真实承载；宪法门新增「零空壳文件」AST 检查防复发。

### 🛡️ 门禁 / 测试 / CI
- `check_constitution.py` 六道 → **八道**：撤销「空壳名黑名单」（这些名字现为真实实现），
  改为 `__all__` 静态完整性 + 基于 catalog 的正向覆盖 + 零空壳文件；
  `QPen.setWidth` 检查收窄为 AST 识别，不再误伤 `QRectF.setWidth(qreal)`。
- 新增 `tests/unit/test_catalog.py`（台账 / 签名 / 门禁可复跑）与
  `tests/unit/test_full_ecosystem.py`（台账驱动 112 个 qt_class 逐个实例化 + `grab()` +
  指令 attach/detach + 明暗主题重绘）。`test_public_api.py` 旧黑名单断言改为 catalog 正向覆盖。
- CI 接入 `gen_catalog.py --check` / `check_catalog.py` / 宪法门 / pytest / ruff / import-linter；
  `mkdocs.yml` nav 挂 `CATALOG.md`。
- ruff 9 条新代码风格问题清零；`TableModel` B008、`directives.py` SIM105 修复。
- 🆕 17:38 `--smoke` 接入 CI：新增独立步骤 `python gallery/gallery.py --smoke`
  （catalog 驱动离屏自检）；ruff 检查范围 `src/ tests/ scripts/` →
  **`src/ tests/ scripts/ gallery/`**；`[tool.ruff] src` 死路径 `examples` 校准为 `gallery`；
  双语 README / docs/index / quickstart 命令块同步。史料段（15:02 封版记录、16:47 报告验收表）不回改。

### 📝 文档口径校准
- README / README_zh / docs/index / architecture / quickstart 由「封版边界、Table 未实现」
  校准为全生态现行口径；`HANDOFF.md` / `SEALED_REPORT.md` / `AI_CONSTITUTION.md` 旧段标史料并追加现行段。
- 双语 README 增版本烙印：`pinned=2.35.5`、`observed=2.36.0`（只登记、不投影）。

### 🔧 边界
- 零 QML / 零 pyside-nova 源码改动；不升版、不重签 pyside-nova 冻结面、不升 pin。
- **未 commit / push / tag / PyPI / 站点**——发布动作全归 CSA。

### 🆕 18:08 观感 / 封版徽标 / 文档 / 接续锚点（现行追加）

- **暗色原生标题栏**：`gallery/gallery.py` 复用 `utils/window_utils.py::enable_dark_title_bar`
  （DWM 属性 20 → 19 回退、QTimer 时序兜底），新增 `showEvent` 与 `themeChanged` 双向联动；
  `set_app_user_model_id()` 在创建窗口前预置 `pyside-quasar.gallery.1_0_0`。实测
  `DwmGetWindowAttribute(20)` 回读 `1 → 0 → 1`、`WM_GETICON` small/big 句柄非空。
- **企业级旗舰版封版徽标**：新增 `resources/icons/pyside-quasar-sealed.svg`（唯一手写源：
  合金底板 / 金色封印边框 / 几何 `Q` / 六个 L1~L6 节点 / 虚线台账轨道 / 缎带刻
  `v1.0.0 · SEALED`，源签名 `24dfd4a87927bfa6`）；新增 `scripts/gen_sealed_icon.py`
  派生 8 张 PNG（16~512）+ 多尺寸 ICO（16~256）+ `manifest.json`（sha256 清单），
  手写 ICO 容器零第三方依赖、`--check` 只比哈希、跨平台确定。gallery 以 ICO 作窗口 /
  应用图标。**升版必须改 SVG 并重跑生成器，生成物禁手改**。
- **文档 / CI**：双语 README 增徽标与「封版徽标 / 组件画廊 / 项目入口」三章；
  `docs/index.md` / `quickstart.md` / `theming.md` 同步现行口径；CI 增
  「封版徽标生成器幂等」步骤（共 9 步）。史料段零回改。
- **接续锚点**：新增根目录 `PROMPT.md`（自包含 §A / §0~§10 状态快照、三段式接续协议、
  法源链 / 门禁 / 工作树边界 / 10 条坑位），支撑本库独立运维。
- **构建面如实登记**：外部 `git add` 使 15:02 移动的 `resources_rc.py`（1,351,669 B qrc
  编译产物）进入打包面，本轮 build 为 sdist 598,427 B / wheel 634,983 B（90 文件），
  EXIT=0、非代码缺陷；若发布前不携带该产物，须 CSA 调整打包口径。
- **边界**：零 `src/pyside_quasar` 改动 / 零生成物手改 / 零史料回改；不升版 / 不重签 /
  不升 pin；工作树 482 项、暂存区 365 项（历史遗留 + 本轮新增），
  **未 commit / push / tag / PyPI / 站点**（发布归 CSA）。

---

## [1.0.0] - 2026-11-28 — 企业级旗舰版封版（15:02 史料口径）

> 本段记录 15:02 封版时点的事实；标题中的「后续不再维护」与下方「空壳不进 API」
> 已被上方 `[Unreleased]` 全生态补齐覆盖。史料内容原样保留，不回改。

重构自 0.2.2 遗留原型，按「真实资产封版」口径一次性封版：只暴露真实可用实现，空壳不进 API。

### ✨ 架构与 API
- 顶层 `__init__.py` 去空壳化：移除 24 个未来组件懒加载承诺，`__all__` 45 项 100% 可解析（`get_available_components()` 全 True）。
- 补全已实现但未导出的真实类：`Radio` `RadioSize` `CheckboxState` `ButtonPaintState` `DialogPosition` 等。
- 修 `avatar.py` 运行时 `KeyError: typing.Any`（Enum 泛型注解）——遗留库此前 `import` 即崩。
- 扩展主题语义 token：`negative` `positive` `warning` `text_on_primary` `on_surface`；组件硬编码色全部改走 `Color` / `theme_manager`。

### 🛡️ 宪法合规（六道门机检）
- `scripts/check_constitution.py`：Zero QSS 白名单 · `setWidthF` · 硬编码色 token 化 · 防御性 disconnect · API 无空壳 · 无污染。
- 修 233 条 ruff 存量（现代化 `Optional→|` / 编码声明 / 导入排序），源码 + 测试 + 脚本全净。
- 更新 `AI_CONSTITUTION.md`：明确 Zero QSS 白名单范围（原生控件主题适配例外）。

### 🧪 测试与 CI
- 填充 3 个 0 行 GitHub Actions（CI / Docs / Release），接入宪法门 + 无头 pytest + ruff + 构建。
- 新增 `tests/unit/test_public_api.py`（封版 API 面）与 `test_components_smoke.py`（全组件离屏实例化 + 主题 token）。
- 修 pytest `qt_api` 配置（环境无 pytest-qt），改纯 offscreen 原生 QApplication。

### 📝 文档
- README / README_zh 重写 Quick Start（修正不存在的 `QuasarTheme` 导入）、真实组件表、1.0.0 声明与封版边界。
- 补齐 index / quickstart / theming / architecture / components/button 5 个占位文档；配置 mkdocs.yml。

### 🔧 构建
- `pyproject.toml` 版本 0.2.2 → 1.0.0；修 `project.license` 格式（setuptools 兼容）。

---

## [0.2.2] - 2026-11-17
- 版本收敛与发布准备（tag `v0.2.2`）。

---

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
