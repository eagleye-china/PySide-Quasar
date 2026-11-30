# PySide-Quasar 1.0.0

<p align="center">
  <img src="resources/icons/pyside-quasar-sealed.svg"
       alt="pyside-quasar 1.0.0 封版徽标" width="168">
</p>

> **受 Quasar 启发的企业级 PySide6 组件框架 · 纯 QPainter 自绘 · 零 QSS · 高 DPI 就绪。**

[English](README.md) | 简体中文

[![PyPI version](https://img.shields.io/pypi/v/pyside-quasar?color=blue&label=PyPI)](https://pypi.org/project/pyside-quasar/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**PySide-Quasar** 是面向企业桌面应用的 PySide6 UI 组件框架，受 Vue *Quasar Framework*
的设计语言启发。所有自绘组件通过 `QPainter` 原生绘制，**零 QSS 依赖**，规避跨平台样式
崩坏与高 DPI 糊边问题。适合工业控制、监控大屏、数据密集型桌面客户端。

> **现行口径 — Quasar 全生态对标。** 以 Quasar **2.35.5** 官方 `dist/api`
> **156 条**（123 组件 + 13 指令 + 20 插件）为唯一上游法源，适用域内 **146 条**逐条建成
> 真实可实例化、可绘制、走 theme token 的 QtWidgets 类 / QObject 服务；10 条 Web/Vue
> 专属条目如实登记面外，不造空壳。逐条台账见 [docs/CATALOG.md](docs/CATALOG.md)，
> 唯一上游法源为 pyside-nova 已核定的 `manifest-2.35.5.json`。
>
> 版本烙印：`pinned = 2.35.5`、`observed = 2.36.0`（只登记、不投影，与 pyside-nova 同口径）。
>
> *史料注记：* 15:02「1.0.0 封版 / 后续不再维护」口径已被 CSA「对标全生态、补齐全部组件」
> 新指令覆盖。版本元数据仍为 `1.0.0`，升版须 CSA 拍板，小诺不擅自改动。

---

## 快速开始

```bash
pip install pyside-quasar==1.0.0
```

```python
import sys
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget
from pyside_quasar import Button, Card, Checkbox, theme_manager, ThemeMode

app = QApplication(sys.argv)
theme_manager.set_mode(ThemeMode.DARK)

root = QWidget()
layout = QVBoxLayout(root)
layout.addWidget(Button("打开"))
layout.addWidget(Checkbox("启用高级设置", checked=True))
layout.addWidget(Card())
root.show()
sys.exit(app.exec())
```

完整指南：[快速开始](docs/quickstart.md) · [主题系统](docs/theming.md)

---

## 组件（全生态）

| 层 | 真实 Qt 承载 |
|---|---|
| **L0 基建** | `theme_manager` `ThemeManager` `Color` `Token` `EventBus` `Store` `Router` `Translator` `Validator` `QuasarPainted` `PaintSpec` |
| **L1 基础** | `Button` `Input` `Checkbox` `Switch` `Radio` `Chip` `Slider` `Range` `Spinner`+`SpinnerType`（23 变体）`Rating` `Knob` `Banner` `Breadcrumbs` `Icon` `Separator` `Space` `Skeleton` `ColorPicker` `DatePicker` `TimePicker` `FileInput` `Editor` `Uploader` `Video` `Image` `Form` `BtnDropdown` `BtnGroup` `BtnToggle` `Fab` `FabAction` |
| **L2 容器** | `Card` `Tabs` `Dialog` `Bar` `Toolbar` `Header` `Footer` `Page` `PageContainer` `Drawer` `ExpansionItem` `Splitter` `Menu` `PopupProxy` `PopupEdit` `List` `Item` `ScrollArea` `Layout` `Stepper` `Timeline` `Carousel` `TabPanels` |
| **L3 数据** | `Table`（+`TableModel` / `TableDelegate`）`MarkupTable` `Tree` `Select` `Pagination` `VirtualScroll` `InfiniteScroll` |
| **L4 反馈** | `Toast` `Tooltip` `Notification`+`NotificationRegistry` `AjaxBar` `InnerLoading` `BottomSheet` |
| **L5 指令** | 13 个真实 `QObject` 事件过滤承载（`RippleDirective`、`TouchSwipeDirective` …） |
| **L6 服务** | 13 个真实 `QObject` 服务（`ScreenService`、`PlatformService`、`NotifyService`、`LocalStorageService` …） |
| **壳层** | `MainLayout` `AuthLayout` `BlankLayout` `QuasarLayout` · `LoginPage` `DashboardPage` `SettingsPage` `QuasarPage` |

程序化自检：

```python
import pyside_quasar as pq
assert all(pq.get_available_components().values())   # 185 个公开名 100% 可解析
```

### 诚实边界

台账**不宣称** 156 条 1:1 完整复刻：

- `widget` 67 · `alias` 20 · `family` 30 · `directive` 13 · `service` 16 = **146 条适用域**，
  每条都有真实可实例化的 Qt 类 / QObject 服务。
- `out_of_scope` **10 条**为 Web/Vue/浏览器专属语义（`QNoSsr`、`QFormChildMixin`、
  `QIntersection`、`QResizeObserver`、`QScrollObserver`、`QResponsive`、`AddressbarColor`、
  `AppWakeLock`、`Meta`、`SessionStorage`）：显式登记，不算覆盖、不造空壳。
- 23 个 `QSpinner*` 变体归纳为一个参数化 `Spinner` + `SpinnerType` 枚举，不是 23 个空壳。
- widget 规格为声明式语义载体，交互深度按 `custom` 分级。**不虚高、不放宽口径凑数。**

逐条台账（脚本派生、签名封印、禁手改）见 [docs/CATALOG.md](docs/CATALOG.md)。

---

## 主题

单一事实源：`theme_manager` + `Color`，组件内禁止硬编码颜色。

```python
from pyside_quasar import theme_manager, ThemeMode

theme_manager.set_mode(ThemeMode.LIGHT)
theme_manager.toggle()
print(theme_manager.get_color("primary"))
theme_manager.themeChanged.connect(lambda mode: print("主题 ->", mode))
```

> Windows 下画廊还会通过 DWM（`utils/window_utils.py`）让**原生标题栏**随主题同步；
> `QPalette` 管不到操作系统绘制的非客户区。

---

## 封版徽标

企业级旗舰版封版徽标位于 [`resources/icons/`](resources/icons/)：

| 产物 | 作用 |
|---|---|
| `pyside-quasar-sealed.svg` | **唯一手写源** —— 合金底板 + 金色封印边框 + 几何 `Q` + 六个分层节点（L1~L6）+ 虚线台账轨道；缎带刻 `v1.0.0` |
| `pyside-quasar-sealed_{16..512}.png` | 8 个生成位图尺寸 |
| `pyside-quasar-sealed.ico` | 生成的多尺寸 ICO（16→256），供 Windows 标题栏 / 任务栏 |
| `manifest.json` | 生成的 sha256 清单（源 + 每个产物） |

```bash
python scripts/gen_sealed_icon.py          # 从 SVG 重新生成
python scripts/gen_sealed_icon.py --check  # 幂等机检（只比哈希、跨平台确定）
```

> 版本烙印是图案的一部分：**升包版本必须改 SVG 并重跑生成器**；生成物一律禁手改。
> `--check` 只比哈希、不重渲染像素，因此 Linux / Windows CI 结果一致。

---

## 组件画廊

```bash
python gallery/gallery.py                 # 打开窗口
python gallery/gallery.py --smoke        # 离屏构建 + grab，供 CI 复用
python gallery/gallery.py --shot out.png # 导出截图后退出
```

画廊**由台账驱动**：运行时现读 `parity/quasar_catalog.json`，不手写 156 条清单。
9 个分组（概览 / L1~L4 / L5 指令 / L6 服务 / 布局壳·模板 / 面外登记）、138 张卡片、
99 个真实 `QWidget` 实例 + 13 个 QObject 服务登记。窗口与应用图标均使用封版徽标
（并预置 Windows AppUserModelID），Windows 下**原生标题栏随主题联动** —— `DARK` →
沉浸暗色、`LIGHT` → 浅色，每次切换都通过既有的 `utils/window_utils.py` DWM 封装重新应用。
外壳自身仍保持 Zero QSS（仅 `QPalette` + 语义 token）。

---

## 项目入口

[`PROMPT.md`](PROMPT.md) 是自包含的跨会话接续提示词，内含完整状态快照：法源链、
156 条逐条台账、公开 API 面、八项质量门禁、工作树 / 发布边界、环境坑位与接续协议。
**接续本库时先读它**；磁盘版即唯一事实源。

---

## 质量门禁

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

CI 每次 push 自动执行全部门禁。详见 [架构文档](docs/architecture.md)。

---

## 与 pyside-nova 的关系

两者同为「Inspired by Quasar」的姊妹项目，技术栈不同：pyside-quasar 走 QtWidgets +
QPainter；**pyside-nova** 走 QtQuick / QML。共享设计启发与已核定的 Quasar 2.35.5 上游法源，
代码与 API 相互独立；文案统一用 Inspired by，禁 fork / port / derived-from 表述。

---

## 许可

MIT，允许商用。详见 [LICENSE](LICENSE)。

<p align="center"><sub>如果这个项目帮到你，欢迎 <a href="https://ifdian.net/a/eagleye168600">请我喝杯咖啡</a> ☕ —— 完全自愿，不设任何回报。</sub></p>
