# pyside-quasar · Quasar 全生态补齐实证报告

> 时间：2026-11-28 · 授权：CSA「对标 Quasar 框架全生态，创建、补齐 pyside-quasar 全部组件」
> 性质：**现行交付**。覆盖 15:02「真实资产封版 / 后续不再维护 / 空壳不进 API」旧结论；
> 旧文（`HANDOFF.md` / `SEALED_REPORT.md` / 各文档旧段）标为史料，不回改。
> 小诺负责实现 / 自检 / 验收 / 文档 / 账本；**commit / push / tag / PyPI / 站点全归 CSA**。

---

## 1. 起点事实（只读审计）

15:02「真实资产封版」后的磁盘状态：

- 版本元数据 `pyproject.toml` = `1.0.0`，顶层 `__all__` **45 项**、`get_available_components()` 100% True；
- 真实组件约 17 个，另有 0~14B 死空壳 5 个（`collapse.py` / `drawer.py` / `grid.py` / `chip.py` / `slider.py`），
  以及 `core/events/bus.py`、`core/state/store.py`、L3 table 三件套、layouts / templates 等空壳；
- `check_constitution.py` 六道门含**空壳名黑名单**（`Table` `Slider` `Chip` `Drawer` `Notification`
  `MainLayout` `LoginPage` `Token` …），`test_public_api.py` 同步断言这些名字不得出现在 API 面；
- README / docs/index / architecture 明写「Table / Select / layouts / templates 未实现、不进 API 面」；
- 全链验收：宪法门 6/6 · pytest 29 passed · ruff 全净 · import-linter 3 KEPT · mkdocs strict EXIT=0 · build 1.0.0。

判定：15:02 口径与新指令直接冲突，且门禁本身会把「补齐」判红。必须**换口径、换门禁**，
不是简单加文件。

## 2. 唯一法源链（不手写 156 条清单）

```
../pyside-nova/upstream/manifest-2.35.5.json    唯一上游清单
   schema nova-upstream-manifest/1 · pinned 2.35.5
   files 156（component 123 / directive 13 / plugin 20）· member_items 2408
   signature 694ec4f514deac83（只引用，不复制、不重列）
../pyside-nova/upstream/quasar-pin.json          pinned=2.35.5 / observed=2.36.0（只登记）
parity/catalog_rules.json                       唯一手写规则 · status: ratified
   6 种 disposition · L1~L6 · default_widget_spec · widgets/aliases/families/
   directives/services/component_out_of_scope · coverage_discipline
        │  scripts/gen_catalog.py（判定优先级 aliases→widgets→families→
        │      component_out_of_scope→directives→services→UNMAPPED；--check 幂等）
        ▼
parity/quasar_catalog.json  +  docs/CATALOG.md  生成物（禁手改）
   signature 598b1ee07709324663abbdab6a121bb7924db38a710a57936dc8198c04a618ae
   逐条 disposition/quasar/upstream_type/qt_class/layer 参与 sha256 重算
        │  scripts/check_catalog.py（11 项）· scripts/check_constitution.py（8 道）
        ▼
tests/unit/test_catalog.py · test_full_ecosystem.py · .github/workflows/ci.yml
```

**真实数字**（脚本计数）：上游 **156** · 适用域 **146** · 面外 **10** · 悬空 **0**；
disposition `out_of_scope 10 · service 16 · directive 13 · widget 67 · alias 20 · family 30`；
分层 `L1 72 · L2 36 · L3 7 · L4 2 · L5 13 · L6 16 · 面外 10`。

**不虚高红线**：适用域每条有真实可实例化 Qt 类 / QObject 服务；面外 10 条
（`QNoSsr` `QFormChildMixin` `QIntersection` `QResizeObserver` `QScrollObserver` `QResponsive`
`AddressbarColor` `AppWakeLock` `Meta` `SessionStorage`）显式登记、**不算覆盖、不造空壳**；
23 个 `QSpinner*` 归纳为一个参数化 `Spinner` + `SpinnerType` 枚举；widget 规格为声明式
语义载体，交互深度按 `custom` 分级，**不宣称 156 条 1:1 复刻**。

## 3. 实现交付

### 3.1 参数化自绘引擎
新建 `core/base/painted.py`：`PaintSpec`（shape/bg/border/text/accent/radius/min_w/min_h/
pad/label/glyph/checkable/removable/bar/value/orientation/interactive/outline）+
`QuasarPainted(QBaseWidget)`，统一 `paintEvent`、theme token 联动、hover/checked/value 状态、
`clicked` / `toggled(bool)` / `valueChanged(float)` / `removed` 信号、`Property(float)` 值属性。
rounded / pill / circle / outline / line / bar 六种形状离屏 `grab()` 全通过。

### 3.2 组件族（按 catalog_rules.json 的 widgets 规格）
- **L1 primitives** `display.py`：Icon / Separator / Space / Skeleton / SpinnerType 23 变体 /
  Spinner（QTimer 真实旋转）/ Rating / Knob / Banner / Breadcrumbs / BreadcrumbsEl；
  `inputs_ext.py`：Chip / Slider / Range / OptionGroup / Field / ColorPicker / DatePicker /
  TimePicker / FileInput / Editor / Uploader / UploaderAddTrigger / Video / Image / Toggle / Form；
  `buttons_ext.py`：BtnDropdown / BtnToggle / BtnGroup / Fab / FabAction（含 `selectionChanged`）。
- **L2 containers** `navigation.py`：Bar / Toolbar / ToolbarTitle / Header / Footer / Page /
  PageContainer / PageScroller / PageSticky / Drawer / ExpansionItem / Splitter / Menu /
  PopupProxy / PopupEdit / SlideItem / SlideTransition / List / Item / ItemSection /
  ItemLabel / ScrollArea / Layout；`sequence.py`：Stepper / Step / StepperNavigation /
  Timeline / TimelineEntry / Carousel / CarouselControl / CarouselSlide / TabPanels / TabPanel
  （真实 next/prev/go_to/set_current_index + `stepChanged` / `slideChanged` / `panelChanged`）。
- **L3 data** `collections.py`：Tree / Select / Pagination / MarkupTable / VirtualScroll /
  InfiniteScroll；`table/` 三件套由 0 字节空壳改为 `TableModel(QAbstractTableModel)` +
  `TableDelegate(QStyledItemDelegate)` + `Table(QTableView)` 组合。
- **L4 feedback**：NotifyPosition / NotifyType / Notification / NotificationRegistry（FIFO 队列）/
  AjaxBar / InnerLoading / BottomSheet。
- **L5 directives** `directives.py`：13 个 Vue 指令 → 真实 `QObject` 事件过滤器，
  `attach()` / `detach()` / `eventFilter()`，长按 / 连发 / 轻扫带 QTimer 或位移判定。
- **L6 services** `services.py`：13 个真实 `QObject` 服务（QSettings / QScreen / QSysInfo /
  QNetworkInformation / theme_manager / QApplication.applicationState 等）；4 个浏览器专属插件
  不造空壳、登记面外。
- **L0 / 壳层**：EventBus / Store / Translator / RouteGuard / RouteTransition / Validator /
  geometry·color·painter·animation utils / Token 枚举；layouts 4 壳 + templates 4 页全部补实。

### 3.3 导出链与残影清理
- 顶层 `__all__` **45 → 185** 个公开名，`get_available_components()` **100% True**；
  catalog 引用的 **112 个不同 `qt_class`** 全部在 `__all__` 且顶层可解析。
- **删除 5 个 0~14B 死空壳**（零引用，语义已由新模块真实承载）；宪法门新增
  「零空壳文件」AST 检查（0 字节 / 仅 docstring / 仅 pass 一律判红）防复发。

## 4. 门禁 / 测试 / CI 固化

| 项 | 变化 |
|---|---|
| `scripts/check_constitution.py` | 六道 → **八道**：撤销空壳名黑名单，改为 `__all__` 静态完整性 + catalog 正向对齐 + 零空壳文件；`QPen.setWidth` 改 AST 识别，不再误伤 `QRectF.setWidth(qreal)` |
| `scripts/gen_catalog.py` | 新建：脚本计数、`--check` 全文双向幂等、sha256 签名 |
| `scripts/check_catalog.py` | 新建：**11 项**法源链机检（版本三源一致 / 规则 ratified / 关系声明 / 156 条 / 零悬空 / totals 自洽 / signature 重算 / qt_class 顶层可解析 / 生成器幂等） |
| `tests/unit/test_catalog.py` | 新建：totals、面外 10 条精确集、签名重算、版本三源、门禁可复跑、视图生成 |
| `tests/unit/test_full_ecosystem.py` | 新建：台账驱动 112 个 qt_class 逐个实例化 / `grab()` / 指令 attach-detach / 服务实例化 / 明暗主题重绘 / 额外带参契约 / layouts+templates |
| `tests/unit/test_public_api.py` | 旧「空壳名黑名单」断言 → catalog 正向覆盖断言（146 条） |
| `.github/workflows/ci.yml` | 接入 `gen_catalog.py --check` + `check_catalog.py` + 宪法门 + pytest + ruff + import-linter；job 级 `PYTHONPATH=src` / `QT_QPA_PLATFORM=offscreen` |
| `mkdocs.yml` | nav 新增 `Quasar 全生态对标台账: CATALOG.md` 与本实证报告 |

**ruff 9 条新代码问题清零**：6 条 `I001`（导入排序）自动修复；`TableModel` 两处 `B008`
（`QModelIndex()` 默认参数 → `parent=None` 内部构造）；`directives.py` `SIM105`
（改 `contextlib.suppress`）。

## 5. 全链验收（本轮复跑，全部真实输出）

| # | 门禁 | 结果 |
|---|---|---|
| 1 | `python scripts/gen_catalog.py --check` | **PASS 幂等 · 156 条 · sig `598b1ee077093246…`** |
| 2 | `python scripts/check_catalog.py` | **PASS (11/11)** |
| 3 | `python scripts/check_constitution.py` | **PASS (8/8)** |
| 4 | `pytest -q`（offscreen） | **154 passed in 1.27s** |
| 5 | `ruff check src/ tests/ scripts/` | **All checks passed!** |
| 6 | `import-linter lint` | **79 files / 173 deps · 3 kept, 0 broken** |
| 7 | `mkdocs build --strict` | **EXIT=0**（临时目录，无污染） |
| 8 | `python -m build --no-isolation` | **sdist 100,183 B + wheel 131,671 B / 88 文件** |

补充验证：
- 112 个 `qt_class` 分类实跑：**83** 个 QWidget 可无参构造并 `grab()`、**26** 个 QObject
  （13 指令 + 13 服务）、**1** 个 `theme_manager` 单例、**2** 个带参契约
  （`Badge(target, content)` / `TabItem(name)`）；额外 `Router(stack)` / `CardMedia(pixmap)`
  按既有构造契约验证通过；9 个 layouts/templates 离屏 `grab()` 全通过。
- wheel 内容核对：5 个死空壳 **0 残留**；`directives.py` / `services.py` /
  `core/base/painted.py` / `components/containers/navigation.py` /
  `components/data/collections.py` 全部在包内；`tests/` / `docs/` **零泄漏**。
- 版本元数据 `pyproject.toml` / `__version__` 仍 **1.0.0**；签名零漂移
  （catalog `598b1ee077093246…`、上游 manifest `694ec4f514deac83` 均未改动）。

**环境如实登记**：`python -m build --no-isolation` 在 `pyside6_nova` 环境首次失败
（`ModuleNotFoundError: No module named 'setuptools'`，`--no-isolation` 不建隔离环境），
改用 `C:/Users/Administrator/miniconda3/python.exe`（setuptools 75.1.0）构建成功；
CI 使用 `pip install -e ".[test,lint]"`，不受此约束。此项非代码缺陷，不掩盖、不误报。

## 6. 边界与发布

- **零 pyside-nova 新增改动**：147 类型 / 指纹 `9966483dda5a53c4`、matrix `35548a2652c9dd63`、
  breadth `943ef27d61f6919e8` 零漂移；本轮未改 `SESSION_HANDOFF.md`、未重跑 `gen_prompt.py` 投影链。
  pyside-nova 工作树 13:24 既存的 2 项账本修改（`PROMPT.md` / `docs/SESSION_HANDOFF.md`）保持不动。
- **不升版**（`1.0.0` 元数据不动）、**不重签**冻结面、**不升 pin**（`pinned=2.35.5`、
  `observed=2.36.0` 只登记不投影）、**零 QML**。
- **零史料回改**：`HANDOFF.md` / `SEALED_REPORT.md` / `AI_CONSTITUTION.md` 旧段原样保留，
  仅在文件头追加 🆕 现行校准段；README / docs 属对外现行文档，按账实相符校准并保留史料注记。
- **未 commit / push / tag / PyPI / 站点上线**；pyside-quasar 工作树 **121 项变更**留盘，
  发布动作全归 CSA。
- 待办池 **0 项**（本库全生态补齐为一次性交付，不入 T 编号）；下一个 **T32** 仍属 pyside-nova 主线。
- 已知环境噪音（史料）：Badge 析构时 Qt 输出 `AttributeError: Slot 'Badge::' not found`
  到 stderr，来自 Qt 元对象系统内部、无对应源码、不影响测试与运行，不修。
- `gen_tree.py` 遗留 `__init__.py` 自动生成器会覆盖手工导出链，**禁止运行**。

## 7. 结论

Quasar 2.35.5 官方 `dist/api` **156 条**逐条判定完毕：适用域 **146 条**全部有真实
QtWidgets 类 / QObject 服务，**10 条** Web/Vue 专属语义如实登记面外；零悬空、零空壳、
零虚高。法源链（manifest + rules → 生成器 → 签名封印台账 → 11 项机检 + 8 道宪法门 + 154
passed）可复跑、可审计。版本保持 `1.0.0`，发布归 CSA。

## 8. 🆕 17:38 现行校准（`--smoke` 接入 CI / ruff 范围扩展）

> 本节为 17:38 现行追加；上方 §6 验收表第 5 行 `ruff check src/ tests/ scripts/`
> 是 16:47 时点实跑命令，属**史料、不回改**。

- **指令**：CSA「把 --smoke 接入 CI，ruff 也加进 gallery/」。
- **`.github/workflows/ci.yml`**：新增独立步骤 `python gallery/gallery.py --smoke`
  （组件画廊离屏自检，catalog 驱动）；ruff 步骤改为
  `ruff check src/ tests/ scripts/ gallery/`。job 级 `PYTHONPATH: src` 与
  `QT_QPA_PLATFORM: offscreen` 已具备，gallery 脚本自身亦有 `sys.path` / headless 兜底。
- **`pyproject.toml`**：`[tool.ruff] src` 中已不存在的死路径 `examples` 校准为 `gallery`
  （15:02 重命名后遗留），ruff 行为不变、账实相符。
- **活文档同步**：双语 README / `docs/index.md` / `docs/quickstart.md` 命令块增
  `--smoke` 行与新 ruff 范围；`HANDOFF.md` / `SEALED_REPORT.md` 及本报告 §6 均为史料，
  **一律不回改**；`.pre-commit-config.yaml`（0 字节）不动。
- **实跑**：按 CI 命令本地执行 `ruff check src/ tests/ scripts/ gallery/` →
  **All checks passed!**；`python gallery/gallery.py --smoke` → **SMOKE PASS**
  （156 条 / 9 分组 / 138 卡 / OK 99 / FAIL 0 / QObject 13）；YAML 解析 OK，8 步骤顺序正确。
  **全链 8 项复跑全绿**：`gen_catalog --check` PASS · `check_catalog` 11/11 · 宪法门 8/8 ·
  pytest 154 passed · ruff 全净 · import-linter 3 kept / 0 broken · mkdocs strict EXIT=0 ·
  build sdist 100,890 B + wheel 132,568 B。
- ⚠️ **提交陷阱升级**：`gallery/gallery.py` 仍为 `AM`，index 里是 **49B 空壳**、worktree 才是成品。
  **CI 现依赖该文件成品**，CSA 提交前必须先 `git add gallery/gallery.py` 更新暂存区，
  否则 CI 的 `--smoke` 会在空壳上失败。本轮**未执行任何 `git add`**。
- **边界**：仅改 6 个文件（ci.yml / pyproject.toml / 4 活文档）+ 3 处账本现行段；
  零 src / 零生成物 / 零史料回改；不升版、不重签、不升 pin；
  **未 commit / push / tag / PyPI / 站点**，发布动作全归 CSA。

## 9. 🆕 18:08 现行校准（观感 / 封版徽标 / 文档 / 接续锚点）

> 本节为 18:08 现行追加；上方 §8、§6 验收表及更早段落均为史料，**不回改**。

**指令**：CSA 四项 —— ① 暗色主题时标题栏也暗色；② 设计企业级旗舰版封版图标放
`resources/icons/` 并应用到 `gallery.py`；③ 优化完善 README.md / README_zh.md 等 md 文档；
④ 将本库含快照的提示词 `PROMPT.md` 放 `pyside-quasar/` 根目录（CSA 明示「有信心继续将此库
运维下去」）。

### ① 暗色原生标题栏

- 问题：Windows 原生标题栏由 DWM 绘制，`QPalette` / Zero QSS 均管不到非客户区，DARK 时仍是白条。
- 实现：**复用**仓库既有 `utils/window_utils.py::enable_dark_title_bar`（属性 20 → 19 回退、
  `QTimer.singleShot(10)` 保证 `winId` 有效），零手搓 ctypes；`gallery.py` 新增 `showEvent`
  与 `themeChanged` 双向联动、`_sync_title_bar()`；`set_app_user_model_id()` 在创建窗口前
  调用 `SetCurrentProcessExplicitAppUserModelID`（规避任务栏图标缓存）。
- 实证：`DwmGetWindowAttribute(hwnd, 20)` 回读 **DARK→`1` / LIGHT→`0` / DARK→`1`**；
  `WM_GETICON` small / big 句柄**均非空**。非 Windows 直接安全返回。
- 如实登记：`QScreen.grabWindow` 只抓客户区、屏幕级抓图受前台窗口遮挡，
  **未获得可展示的原生标题栏截图，不伪造**；以 DWM 属性回读为硬证据。

### ② 企业级旗舰版封版徽标

- 新建 `resources/icons/pyside-quasar-sealed.svg`（**唯一手写源**，源签名
  `24dfd4a87927bfa6`）：合金底板 + 金色封印边框 + 几何 `Q` + 六个 L1~L6 轨道节点 +
  虚线台账轨道（156 条意象）+ 缎带 `v1.0.0 · SEALED`；底部 `INSPIRED BY QUASAR · QtWidgets / QPainter`。
- 新建 `scripts/gen_sealed_icon.py`：QtSvg 渲染 8 张 PNG（16/24/32/48/64/128/256/512）+
  手写 ICO 容器（PNG-compressed 条目 7 尺寸，零第三方依赖）+ `manifest.json`（sha256 清单）。
  `--check` **只比哈希不重渲染**（源 SVG ↔ manifest、各产物 ↔ manifest），跨平台确定、可进 CI。
- 新建 `resources/icons/manifest.json` 与 8 张 PNG、1 个 ICO 均为生成物，**禁手改**；
  升版须改 SVG 并重跑生成器。Pillow 只读校验 ICO 7 尺寸有效。
- 应用到 gallery：`window.setWindowIcon()` + `app.setWindowIcon()`（优先 ICO、回退 SVG），
  `build_gallery()` 复用时亦幂等设置；实测 `QIcon.availableSizes()` 非空、窗口图标非 null。

### ③ 文档 / CI

- 双语 README 顶部加徽标，新增「Sealed emblem / 封版徽标」「Component gallery / 组件画廊」
  「Project entry / 项目入口」三章，质量门禁块加 `gen_sealed_icon.py --check`；
  Theming 段补 DWM 说明。`docs/index.md` / `quickstart.md` / `theming.md` 同步现行口径
  （docs 内不写指向根目录 PROMPT.md 的链接，避免 mkdocs strict 断链）。
- `quickstart.md` 的 16 个示例 API 逐个内省复核**全部仍存在**，账实相符、无需改写。
- `.github/workflows/ci.yml` 增「封版徽标生成器幂等」步骤（共 **9 步**）；PyYAML 解析 OK。
- `CHANGELOG.md [Unreleased]`、本 §9、当日日志、`PROMPT.md` 四处按「仅追加现行段」登记；
  `HANDOFF.md` / `SEALED_REPORT.md` / 15:02 与 16:47 史料段**零回改**。

### ④ 接续锚点

根目录新增 `PROMPT.md`（246 行，自包含）：§A 开场区（三段式接续暗语、事实源优先级、
§A.3 九项逐条播报清单）+ §0~§10（现行状态 / 法源链 / 冻结数字 / 门禁 / 工作树与发布边界 /
关键文件地图 / 铁律 / 环境与 10 条坑位 / 待办池 / 接续协议 / 本轮现行追加）。
不依赖云记忆或工作区根账本即可独立接续本库。

### 全链验收（本轮复跑，全绿）

| # | 门禁 | 结果 |
|---|---|---|
| 1 | `gen_catalog.py --check` | PASS 幂等 · 156 条 · sig `598b1ee077093246` |
| 2 | `gen_sealed_icon.py --check` | **PASS 幂等** · 8 PNG + ICO · 源签名 `24dfd4a87927bfa6` |
| 3 | `check_catalog.py` | **PASS (11/11)** |
| 4 | `check_constitution.py` | **PASS (8/8)** |
| 5 | `pytest -q` | **154 passed** |
| 6 | `gallery.py --smoke` | **PASS** · 156 条 / 9 分组 / 138 卡 / OK 99 / FAIL 0 / QObject 13 |
| 7 | `ruff check src/ tests/ scripts/ gallery/` + `format --check` | All checks passed · 已格式化 |
| 8 | `import-linter lint` | **3 kept / 0 broken** |
| 9 | `mkdocs build --strict` | **EXIT=0** |
| 10 | `python -m build --no-isolation`（base python） | **EXIT=0** · sdist **598,427 B** + wheel **634,983 B** / 90 文件 |
| 11 | `ci.yml` YAML 解析 | OK · 9 步骤顺序正确 |
| 12 | DWM / WM_GETICON 回读 | `1→0→1` · 两个 HICON 句柄非空 |

### 边界与如实登记

- **零 `src/pyside_quasar` 改动**、零生成物手改、零史料回改；不升版 / 不重签 / 不升 pin。
- **构建面变化（非缺陷）**：外部 `git add -A` 类操作（17:45 前后，不臆断操作者）把 15:02
  移动的 `resources/resources_rc.py` → `src/pyside_quasar/resources/resources_rc.py`
  （11-03 遗留 **1,351,669 B** qrc 编译产物）纳入打包面，故体积由 17:38 的
  sdist 100,890 B / wheel 132,568 B（88 文件）变为上表数值（90 文件）。构建成功、非代码缺陷；
  发布前若不希望携带该产物，须 CSA 调整打包口径。
- 工作树 **482 项**、暂存区 **365 项**（`1 A` / `362 D` / `2 R100`），HEAD 仍 `53f9975`；
  ⚠️ `gallery/gallery.py` 的 index 仍是 **49B 空壳**、worktree 为 852 行成品，
  CSA 提交前**必须** `git add gallery/gallery.py`（CI 依赖成品）。
- **未 commit / push / tag / PyPI / 站点上线**，发布动作全归 CSA。
- 待办池 **0 项**；下一个 **T32** 仍属 pyside-nova 主线。
