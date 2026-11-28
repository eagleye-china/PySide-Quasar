# pyside-quasar · Quasar 全生态对标台账

> 唯一上游法源：`../pyside-nova/upstream/manifest-2.35.5.json`（Quasar **2.35.5** dist/api · 156 条）  
> 台账签名：`598b1ee077093246…`（生成器派生，禁手改）  
> 关系：Inspired by Quasar 全生态；本库为 PySide6/QtWidgets 独立实现，非 fork / port / derived-from。

## 1. 总览（脚本计数，禁手写清单）

| 维度 | 分布 |
|---|---|
| 上游条目 | **156**（组件 123 · 指令 13 · 插件 20） |
| disposition | **alias 20** · **directive 13** · **family 30** · **out_of_scope 10** · **service 16** · **widget 67** |
| 适用域内 / 面外 | **146 / 10** |
| 规则悬空 | **0**（零悬空 100%） |
| 分层 | L1 72 · L2 36 · L3 7 · L4 2 · L5 13 · L6 16 · 面外 10 |

> **不虚高**：适用域内条目全部有真实 QtWidgets 类 / QObject 服务；Web/Vue 专属条目如实登记面外（不算覆盖）。widget 规格为声明式语义载体，交互深度按 custom 分级，不宣称 156 条 1:1 完整复刻。

## 2. disposition 定义

| 值 | 含义 |
|---|---|
| `widget` | 有独立 QtWidgets 类（真实可实例化、可绘制、走 theme token） |
| `alias` | 等价承载：映射到已有/他族 QtWidgets 类（如 QToggle→Switch、QTab→TabItem） |
| `family` | 族归纳：多个 Quasar 名归纳到一个参数化组件（如 QSpinner*→Spinner、QTd/Th/Tr→Table） |
| `directive` | Vue 指令 → Qt 事件过滤器 / 手势辅助 QObject（真实 installEventFilter） |
| `service` | Quasar 插件 → QObject 服务，用真实 Qt 能力等价承载（QSettings/QScreen/QSysInfo/theme_manager 等） |
| `out_of_scope` | Web / Vue / 浏览器专属语义，QtWidgets 桌面端无对应，如实登记面外（不算覆盖、不算虚高） |

## 3. 逐条台账（156 条，脚本计数）

| Quasar | 类型 | disposition | Qt 承载 | 层 | 说明 |
|---|---|---|---|---|---|
| `AddressbarColor` | plugin | `out_of_scope` | — | — | 浏览器地址栏着色，桌面 QtWidgets 无对应 |
| `AppFullscreen` | plugin | `service` | `AppFullscreenService` | L6 | QWidget.showFullScreen / showNormal |
| `AppNetwork` | plugin | `service` | `AppNetworkService` | L6 | QNetworkInformation（Qt 6 真实能力） |
| `AppVisibility` | plugin | `service` | `AppVisibilityService` | L6 | QApplication.applicationState 信号 |
| `AppWakeLock` | plugin | `out_of_scope` | — | — | Web WakeLock API，桌面 QtWidgets 无对应 |
| `BottomSheet` | plugin | `service` | `BottomSheet` | L6 | 抽屉式底部弹层 widget |
| `Brand` | plugin | `service` | `BrandService` | L6 | 品牌名/主色元数据（theme_manager.primary） |
| `ClosePopup` | directive | `directive` | `ClosePopupDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Cookies` | plugin | `service` | `WebStorageService` | L6 | QNetworkCookieJar 等价承载 |
| `Dark` | plugin | `service` | `theme_manager` | L6 | 全局明暗主题（已实现，单例） |
| `Dialog` | plugin | `service` | `DialogService` | L6 | Dialog 组件封装 |
| `DropZone` | directive | `directive` | `DropZoneDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `IconSet` | plugin | `service` | `IconService` | L6 | 图标集元数据服务 |
| `Intersection` | directive | `directive` | `IntersectionDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Lang` | plugin | `service` | `I18nService` | L6 | core.i18n.Translator 等价承载 |
| `Loading` | plugin | `service` | `LoadingService` | L6 | Spinner / InnerLoading 组合 |
| `LoadingBar` | plugin | `service` | `AjaxBar` | L6 | QAjaxBar widget 等价承载 |
| `LocalStorage` | plugin | `service` | `LocalStorageService` | L6 | QSettings 持久化等价承载 |
| `Meta` | plugin | `out_of_scope` | — | — | document meta 标签（Web 专属），Qt 用窗口 title 等价，不单列 widget |
| `Morph` | directive | `directive` | `MorphDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Mutation` | directive | `directive` | `MutationDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Notify` | plugin | `service` | `NotifyService` | L6 | Notification widget + 队列管理 |
| `Platform` | plugin | `service` | `PlatformService` | L6 | QSysInfo / QGuiApplication.platformName |
| `QAjaxBar` | component | `widget` | `AjaxBar` | L4 | 本轮补齐的真实自绘组件（feedback） |
| `QAvatar` | component | `alias` | `Avatar` | L1 | 等价承载到既有真实类 |
| `QBadge` | component | `alias` | `Badge` | L1 | 等价承载到既有真实类 |
| `QBanner` | component | `widget` | `Banner` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QBar` | component | `widget` | `Bar` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QBreadcrumbs` | component | `widget` | `Breadcrumbs` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QBreadcrumbsEl` | component | `widget` | `BreadcrumbsEl` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QBtn` | component | `alias` | `Button` | L1 | 等价承载到既有真实类 |
| `QBtnDropdown` | component | `widget` | `BtnDropdown` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QBtnGroup` | component | `widget` | `BtnGroup` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QBtnToggle` | component | `widget` | `BtnToggle` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QCard` | component | `alias` | `Card` | L1 | 等价承载到既有真实类 |
| `QCardActions` | component | `alias` | `CardActions` | L1 | 等价承载到既有真实类 |
| `QCardSection` | component | `alias` | `CardSection` | L1 | 等价承载到既有真实类 |
| `QCarousel` | component | `widget` | `Carousel` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QCarouselControl` | component | `family` | `Carousel` | L2 | 归纳到参数化组件族成员 |
| `QCarouselSlide` | component | `family` | `Carousel` | L2 | 归纳到参数化组件族成员 |
| `QChatMessage` | component | `alias` | `ChatMessage` | L1 | 等价承载到既有真实类 |
| `QCheckbox` | component | `alias` | `Checkbox` | L1 | 等价承载到既有真实类 |
| `QChip` | component | `widget` | `Chip` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QCircularProgress` | component | `alias` | `CircleProgress` | L1 | 等价承载到既有真实类 |
| `QColor` | component | `widget` | `ColorPicker` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QDate` | component | `widget` | `DatePicker` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QDialog` | component | `alias` | `Dialog` | L1 | 等价承载到既有真实类 |
| `QDrawer` | component | `widget` | `Drawer` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QEditor` | component | `widget` | `Editor` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QExpansionItem` | component | `widget` | `ExpansionItem` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QFab` | component | `widget` | `Fab` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QFabAction` | component | `widget` | `FabAction` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QField` | component | `widget` | `Field` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QFile` | component | `widget` | `FileInput` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QFooter` | component | `widget` | `Footer` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QForm` | component | `widget` | `Form` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QFormChildMixin` | component | `out_of_scope` | — | — | Vue mixin（表单校验注入），Qt 用信号/校验器等价 |
| `QHeader` | component | `widget` | `Header` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QIcon` | component | `widget` | `Icon` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QImg` | component | `widget` | `Image` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QInfiniteScroll` | component | `widget` | `InfiniteScroll` | L3 | 本轮补齐的真实自绘组件（data） |
| `QInnerLoading` | component | `widget` | `InnerLoading` | L4 | 本轮补齐的真实自绘组件（feedback） |
| `QInput` | component | `alias` | `Input` | L1 | 等价承载到既有真实类 |
| `QIntersection` | component | `out_of_scope` | — | — | DOM IntersectionObserver，Qt 用可见性/几何事件等价，不单列 widget |
| `QItem` | component | `widget` | `Item` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QItemLabel` | component | `widget` | `ItemLabel` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QItemSection` | component | `widget` | `ItemSection` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QKnob` | component | `widget` | `Knob` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QLayout` | component | `widget` | `Layout` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QLinearProgress` | component | `alias` | `LineProgress` | L1 | 等价承载到既有真实类 |
| `QList` | component | `widget` | `List` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QMarkupTable` | component | `widget` | `MarkupTable` | L3 | 本轮补齐的真实自绘组件（data） |
| `QMenu` | component | `widget` | `Menu` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QNoSsr` | component | `out_of_scope` | — | — | Vue SSR 服务端渲染控制，桌面 QtWidgets 无对应 |
| `QOptionGroup` | component | `widget` | `OptionGroup` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QPage` | component | `widget` | `Page` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPageContainer` | component | `widget` | `PageContainer` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPageScroller` | component | `widget` | `PageScroller` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPageSticky` | component | `widget` | `PageSticky` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPagination` | component | `widget` | `Pagination` | L3 | 本轮补齐的真实自绘组件（data） |
| `QParallax` | component | `alias` | `Carousel` | L1 | 等价承载到既有真实类 |
| `QPopupEdit` | component | `widget` | `PopupEdit` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPopupProxy` | component | `widget` | `PopupProxy` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QPullToRefresh` | component | `alias` | `InfiniteScroll` | L1 | 等价承载到既有真实类 |
| `QRadio` | component | `alias` | `Radio` | L1 | 等价承载到既有真实类 |
| `QRange` | component | `widget` | `Range` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QRating` | component | `widget` | `Rating` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QResizeObserver` | component | `out_of_scope` | — | — | DOM ResizeObserver，Qt 用 resizeEvent 等价 |
| `QResponsive` | component | `out_of_scope` | — | — | CSS 媒体查询断点，Qt 用 resizeEvent 等价 |
| `QRouteTab` | component | `alias` | `TabPanels` | L1 | 等价承载到既有真实类 |
| `QScrollArea` | component | `widget` | `ScrollArea` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QScrollObserver` | component | `out_of_scope` | — | — | DOM 滚动观察，Qt 用 QScrollBar.valueChanged 等价 |
| `QSelect` | component | `widget` | `Select` | L3 | 本轮补齐的真实自绘组件（data） |
| `QSeparator` | component | `widget` | `Separator` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QSkeleton` | component | `widget` | `Skeleton` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QSlideItem` | component | `widget` | `SlideItem` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QSlider` | component | `widget` | `Slider` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QSlideTransition` | component | `widget` | `SlideTransition` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QSpace` | component | `widget` | `Space` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QSpinner` | component | `widget` | `Spinner` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QSpinnerAudio` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerBall` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerBars` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerBox` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerClock` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerComment` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerCube` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerDots` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerFacebook` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerGears` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerGrid` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerHearts` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerHourglass` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerInfinity` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerIos` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerOrbit` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerOval` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerPie` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerPuff` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerRadio` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerRings` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSpinnerTail` | component | `family` | `Spinner` | L1 | 归纳到 Spinner（SpinnerType 参数化 23 变体） |
| `QSplitter` | component | `widget` | `Splitter` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QStep` | component | `family` | `Stepper` | L2 | 归纳到参数化组件族成员 |
| `QStepper` | component | `widget` | `Stepper` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QStepperNavigation` | component | `family` | `Stepper` | L2 | 归纳到参数化组件族成员 |
| `QTab` | component | `alias` | `TabItem` | L1 | 等价承载到既有真实类 |
| `QTable` | component | `widget` | `Table` | L3 | 本轮补齐的真实自绘组件（data） |
| `QTabPanel` | component | `family` | `TabPanels` | L2 | 归纳到参数化组件族成员 |
| `QTabPanels` | component | `widget` | `TabPanels` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QTabs` | component | `alias` | `Tabs` | L1 | 等价承载到既有真实类 |
| `QTd` | component | `family` | `Table` | L2 | 归纳到参数化组件族成员 |
| `QTh` | component | `family` | `Table` | L2 | 归纳到参数化组件族成员 |
| `QTime` | component | `widget` | `TimePicker` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QTimeline` | component | `widget` | `Timeline` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QTimelineEntry` | component | `widget` | `TimelineEntry` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QToggle` | component | `alias` | `Switch` | L1 | 等价承载到既有真实类 |
| `QToolbar` | component | `widget` | `Toolbar` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QToolbarTitle` | component | `widget` | `ToolbarTitle` | L2 | 本轮补齐的真实自绘组件（containers） |
| `QTooltip` | component | `alias` | `Tooltip` | L1 | 等价承载到既有真实类 |
| `QTr` | component | `family` | `Table` | L2 | 归纳到参数化组件族成员 |
| `QTree` | component | `widget` | `Tree` | L3 | 本轮补齐的真实自绘组件（data） |
| `QUploader` | component | `widget` | `Uploader` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QUploaderAddTrigger` | component | `widget` | `UploaderAddTrigger` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QVideo` | component | `widget` | `Video` | L1 | 本轮补齐的真实自绘组件（primitives） |
| `QVirtualScroll` | component | `widget` | `VirtualScroll` | L3 | 本轮补齐的真实自绘组件（data） |
| `Resize` | directive | `directive` | `ResizeDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Ripple` | directive | `directive` | `RippleDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `Screen` | plugin | `service` | `ScreenService` | L6 | QScreen 尺寸 / DPR 真实能力 |
| `Scroll` | directive | `directive` | `ScrollDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `ScrollFire` | directive | `directive` | `ScrollFireDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `SessionStorage` | plugin | `out_of_scope` | — | — | 浏览器 session 存储，桌面 QtWidgets 无对应 |
| `TouchHold` | directive | `directive` | `TouchHoldDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `TouchPan` | directive | `directive` | `TouchPanDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `TouchRepeat` | directive | `directive` | `TouchRepeatDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |
| `TouchSwipe` | directive | `directive` | `TouchSwipeDirective` | L5 | Vue 指令 → Qt 事件过滤器 QObject |

## 4. 边界声明

- 诚实边界：适用域内（QtWidgets 可承载）100% 有真实类；面外条目如实登记，不造空壳、不算覆盖。
- GAP 口径：widget 规格为声明式语义载体，交互深度按组件分级（custom 标记者为完整交互实现），不虚高宣称 156 条 1:1 完整复刻。
- 清单来源：156 条清单来自 pyside-nova 已核定 manifest，本规则表只定义判定规则与组件规格。

---

*本文件由 `scripts/gen_catalog.py` 生成，请勿手改；重跑生成器即可同步。*
