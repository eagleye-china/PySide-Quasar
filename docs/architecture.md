# 架构

## 分层（单向依赖）

```
L0 core/          theme · base · router · state · events · i18n · utils · validation
   ↓
L1 primitives/    显示族（Icon/Separator/Spinner/Skeleton/Banner…）· 输入族（Chip/Slider/Range/Field/Editor…）· 按钮族
   ↓
L2 containers/    导航/布局/序列族（Bar/Toolbar/Drawer/Stepper/Carousel/TabPanels…）
   ↓
L3 data/          Table(Mock→真实 QAbstractTableModel) · Tree · Select · Pagination · VirtualScroll
   ↓
L4 feedback/      Toast · Tooltip · Notification · AjaxBar · InnerLoading · BottomSheet
   ↓
L5 directives/    13 个 QObject 事件过滤器（Qt 事件机制等价承载 Vue 指令）
   ↓
L6 services/      13 个 QObject 服务（QSettings/QScreen/QSysInfo/theme_manager…）
   ↓
layouts/ · templates/   MainLayout / AuthLayout / BlankLayout · LoginPage / DashboardPage / SettingsPage
```

`import-linter` 契约在 `pyproject.toml` 声明（L0 不得反向依赖组件、L1 不得依赖 L2/L3、
组件不得依赖 data）。**全生态补齐后 L3 / layouts / templates / L0 基建均为真实实现**，
15:02 封版时的「空壳、不进 API 面」为史料口径，已撤销。

## 全生态法源链

```
../pyside-nova/upstream/manifest-2.35.5.json  唯一上游清单（156 条 dist/api）
../pyside-nova/upstream/quasar-pin.json       pinned=2.35.5 / observed=2.36.0（只登记）
parity/catalog_rules.json                     唯一手写规则（status: ratified、6 种 disposition）
        │  scripts/gen_catalog.py（脚本计数、--check 幂等）
        ▼
parity/quasar_catalog.json  +  docs/CATALOG.md   生成物（sha256 签名封印逐条 disposition，禁手改）
        │  scripts/check_catalog.py（11 项）/ scripts/check_constitution.py（8 道）
        ▼
tests/unit/test_catalog.py · test_full_ecosystem.py · CI
```

判定优先级 `aliases → widgets → families → component_out_of_scope → directives → services → UNMAPPED`；
零悬空、每条恰好一个 disposition。适用域 146 / 面外 10，`0` ≠ 已覆盖。

## 渲染内核

- `QBaseWidget`（`core/base/widget.py`）：纯自绘组件基类，封装主题监听、焦点环、DPR 探测。
- `QuasarPainted`（`core/base/painted.py`）：全生态补齐引入的参数化自绘引擎，`PaintSpec`
  声明 shape/bg/border/accent/bar/checkable 等规格，统一走 theme token；100+ 组件复用。
- `QuasarWidgetMixin`：为原生控件提供同一套主题 / 焦点语义，组合而非继承。
- `Badge` 用组合 API `Badge.attach_to` / `Badge(target, ...)`，不用 Mixin。

## 全局单例

- `theme_manager`：主题 token 与切换信号（`core/theme/manager.py`）。
- `Router`（`core/router`）、`Store`（`core/state`）、`EventBus`（`core/events`）、
  `Translator`（`core/i18n`）、`FormValidator` / `ValidationRule`（`core/validation`）。

## 宪法红线（机检）

见仓库根 `AI_CONSTITUTION.md` 与 `scripts/check_constitution.py`：
Zero QSS 白名单 · `QPen.setWidthF`（AST 识别，不误伤 `QRectF.setWidth`）· 硬编码色 token 化 ·
防御性 disconnect · `__all__` 静态完整性 · catalog 正向对齐 · 零空壳文件 · 无 `.bak` 污染。
**八道门**任一失败 `rc=1`；另有 `check_catalog.py` **11 项**台账法源机检。

## 组件导出链

子包 `__init__.py`（primitives / containers / data / feedback）导出真实组件类，
顶层 `src/pyside_quasar/__init__.py` 汇总为唯一公开面（185 个公开名）。`__all__` 中每个名称
必须在运行时可解析，且台账适用域每条 `qt_class` 必须在 API 面——
`test_public_api.py`、`test_catalog.py`、宪法门三重锁定。

## 与 pyside-nova 的关系

两者同为「Inspired by Quasar」的姊妹实现，技术栈不同：

| | pyside-quasar | pyside-nova |
|---|---|---|
| UI 技术 | QtWidgets / QPainter | QtQuick / QML |
| 渲染 | 纯 Python 自绘 | QML 声明式 |
| 定位 | 数据密集型桌面客户端 | 企业级 QML 组件库 |
| 上游法源 | Quasar 2.35.5 dist/api 156 条 | 同一份（已核定） |

文案统一用 **Inspired by Quasar**，禁止 fork / port 表述。
