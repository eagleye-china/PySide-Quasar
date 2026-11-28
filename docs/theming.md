# 主题系统

## 单一事实源

颜色只有一个来源：`theme_manager`（`core/theme/manager.py` 的模块级单例）。
业务代码**禁止硬编码颜色**，一律通过 `theme_manager.get_color(token)` 或品牌色
常量 `Color`（`core/theme/palette.py`）获取。宪法门禁会扫描违规硬编码。

## 语义 Token

| Token | 用途 | DARK | LIGHT |
|---|---|---|---|
| `background` | 页面底色 | `#121212` | `#F5F5F5` |
| `surface` | 卡片 / 浮层底色 | `#1E1E1E` | `#FFFFFF` |
| `border` | 边框 | `#37474F` | `#E0E0E0` |
| `text_primary` | 主文字 | `#FFFFFF` | `#212121` |
| `text_secondary` | 副文字 | `#90A4AE` | `#757575` |
| `hover` | 悬浮背景 | 半透明白 | 半透明黑 |
| `primary` | 品牌主色 | `#1976D2` | `#1976D2` |
| `negative` / `positive` / `warning` | 语义状态色 | 见源码 | 见源码 |
| `text_on_primary` | 主色上的文字 | `#FFFFFF` | `#FFFFFF` |
| `on_surface` | 卡片内原生控件底 | `rgba(0,0,0,.10)` | `rgba(0,0,0,.06)` |

品牌色常量（`Color`）：`PRIMARY` `SECONDARY` `ACCENT` `DARK` `POSITIVE`
`NEGATIVE` `INFO` `WARNING` `WHITE` `BLACK` `GREY`。

## 切换与监听

```python
from pyside_quasar import theme_manager, ThemeMode

theme_manager.set_mode(ThemeMode.DARK)
theme_manager.themeChanged.connect(lambda mode: print("theme ->", mode))
```

自绘组件继承 `QBaseWidget`，其 `setup_quasar()` 自动连接 `themeChanged` 并在切换时
`update()` 重绘。原生控件适配（QLabel / QScrollBar / 关闭按钮）走
`theme_manager._apply_global_qss`，颜色同样取自 token——这是 Zero QSS 的唯一白名单，
由 `scripts/check_constitution.py` 机检锁定。

**原生标题栏**：Windows 的非客户区由操作系统绘制，`QPalette` 无法触及。组件画廊通过
`utils/window_utils.py` 的 DWM 封装，在 `DARK` 时设置 `DWMWA_USE_IMMERSIVE_DARK_MODE`
（属性 20，旧系统回退 19）、`LIGHT` 时恢复，主题切换实时联动；非 Windows 安全降级。

## 高 DPI

- 尺寸一律用逻辑像素；`QBaseWidget.px(logical)` 做逻辑→物理换算。
- 画笔宽度用 `QPen.setWidthF(float)`，禁止 `setWidth(int)`（门禁机检）。
- 多显示器 DPR 通过 `core/utils/dpr.py::get_dpr(widget)` 动态获取。
