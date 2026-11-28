# pyside-quasar 1.0.0

> Vue Quasar 全生态的 PySide6 / QtWidgets 实现。纯 QPainter 自绘 · Zero QSS · 全局主题 · 高 DPI。

## 定位

pyside-quasar 用 **QtWidgets**（非 QML / QtQuick）实现 Quasar 的设计语言与组件语义，
面向数据密集型桌面应用（工业控制、监控大屏、企业客户端）。与姊妹库 **pyside-nova**
（QtQuick / QML 路线）共享「Inspired by Quasar」的定位，但技术栈与 API 完全独立。

- **渲染**：自绘组件全部走 `QPainter.paintEvent`，零 QSS 样式依赖。
- **主题**：语义 token 单一源 `theme_manager`，明/暗双主题热切换。
- **高 DPI**：全逻辑像素、`QPen.setWidthF(float)`，多显示器 DPR 自适应。
- **现行口径**：以 Quasar **2.35.5** 官方 `dist/api` **156 条**为唯一上游法源，适用域内
  **146 条**逐条建成真实 Qt 承载；10 条 Web/Vue 专属条目如实登记面外。逐条台账见
  [Quasar 全生态对标台账](CATALOG.md)。
- **史料**：15:02「1.0.0 封版 / 后续不再维护 / 空壳不进 API」口径已被 CSA 新指令覆盖，
  版本元数据仍为 `1.0.0`，升版归 CSA。

## 公开 API（全生态）

| 层 | 真实 Qt 承载 |
|---|---|
| L0 基建 | `theme_manager` `ThemeManager` `Color` `Token` `EventBus` `Store` `Router` `Translator` `Validator` `QuasarPainted` `PaintSpec` |
| L1 基础 | `Button` `Input` `Checkbox` `Switch` `Radio` `Chip` `Slider` `Range` `Spinner`+`SpinnerType` `Rating` `Knob` `Banner` `Breadcrumbs` `Icon` `Separator` `Space` `Skeleton` `ColorPicker` `DatePicker` `TimePicker` `FileInput` `Editor` `Uploader` `Video` `Image` `Form` `BtnDropdown` `BtnGroup` `BtnToggle` `Fab` `FabAction` |
| L2 容器 | `Card` `Tabs` `Dialog` `Bar` `Toolbar` `Header` `Footer` `Page` `PageContainer` `Drawer` `ExpansionItem` `Splitter` `Menu` `PopupProxy` `PopupEdit` `List` `Item` `ScrollArea` `Layout` `Stepper` `Timeline` `Carousel` `TabPanels` |
| L3 数据 | `Table`（+`TableModel` / `TableDelegate`）`MarkupTable` `Tree` `Select` `Pagination` `VirtualScroll` `InfiniteScroll` |
| L4 反馈 | `Toast` `Tooltip` `Notification`+`NotificationRegistry` `AjaxBar` `InnerLoading` `BottomSheet` |
| L5 指令 | 13 个真实 `QObject` 事件过滤承载 |
| L6 服务 | 13 个真实 `QObject` 服务 |
| 壳层 | `MainLayout` `AuthLayout` `BlankLayout` `QuasarLayout` · `LoginPage` `DashboardPage` `SettingsPage` `QuasarPage` |

顶层 `__all__` 共 **185 个公开名**，`get_available_components()` 100% 可解析。

## 诚实边界

台账**不宣称** 156 条 1:1 完整复刻：适用域 146 条各有真实可实例化类 / QObject 服务；
面外 10 条（`QNoSsr`、`QFormChildMixin`、`QIntersection`、`QResizeObserver`、
`QScrollObserver`、`QResponsive`、`AddressbarColor`、`AppWakeLock`、`Meta`、
`SessionStorage`）显式登记，不算覆盖、不造空壳。23 个 `QSpinner*` 变体归纳为
一个参数化 `Spinner` + `SpinnerType` 枚举。widget 规格为声明式语义载体，交互深度
按 `custom` 分级，**不虚高**。详见 [CATALOG.md](CATALOG.md)。

## 组件画廊与封版徽标

`gallery/gallery.py` 是 catalog 驱动的组件画廊：9 个分组 / 138 张卡片 / 99 个真实
`QWidget` 实例，运行时现读 `parity/quasar_catalog.json`（不手写 156 条清单）。

```bash
python gallery/gallery.py                 # 打开窗口
python gallery/gallery.py --smoke        # 离屏自检（CI 复用）
python gallery/gallery.py --shot out.png # 导出截图
```

窗口与应用图标使用 `resources/icons/pyside-quasar-sealed.ico`（企业级旗舰版封版徽标，
缎带刻 `v1.0.0`；唯一手写源为同目录 SVG，生成物由 `scripts/gen_sealed_icon.py` 派生、禁手改）。
Windows 下原生标题栏随主题联动：DARK → 沉浸暗色、LIGHT → 浅色，复用
`utils/window_utils.py` 的 DWM 封装；外壳自身仍为 Zero QSS。

仓库根 `PROMPT.md` 是含完整状态快照的跨会话接续提示词，接续本库时先读它。

## 质量闸

```bash
python scripts/gen_catalog.py --check      # 台账生成器幂等（156 条）
python scripts/gen_sealed_icon.py --check  # 封版徽标生成器幂等
python scripts/check_catalog.py            # 11 项法源链机检
python scripts/check_constitution.py       # 8 道架构宪法门
pytest -q                                 # 无头测试（QT_QPA_PLATFORM=offscreen）
python gallery/gallery.py --smoke         # 画廊离屏自检（156 条 / 9 分组）
ruff check src/ tests/ scripts/ gallery/   # 静态检查
import-linter lint                        # 分层契约
mkdocs build --strict                     # 文档站
```

CI 每次 push 自动执行全部门禁。详见[架构](architecture.md)与[主题](theming.md)。
