# Button 按钮

对标 Quasar `QBtn`，纯 QPainter 自绘（Zero QSS），支持变体 / 形状 / 尺寸 / 图标 / 加载态 / 焦点环。

## 构造

```python
from pyside_quasar import Button, ButtonVariant, ButtonShape, ButtonSize

btn = Button(
    "保存",
    variant=ButtonVariant.FILLED,   # FILLED / OUTLINE / FLAT / PUSH
    shape=ButtonShape.ROUNDED,      # ROUNDED / RECT / CIRCLE
    size=ButtonSize.MD,             # XS / SM / MD / LG / XL
)
btn.clicked.connect(on_click)
```

## 公共 API

| 属性 / 方法 | 类型 | 说明 |
|---|---|---|
| `text()` | `str` | 按钮文字（继承 QPushButton） |
| `variant` | `ButtonVariant` | 只读，构造时设定 |
| `ellipsis` | `bool` | 超宽时省略号（Property，可写） |
| `is_loading` | `bool` | 只读加载态 |
| `set_loading(bool)` | — | 切换加载态，禁用交互并显示 spinner |

## 状态渲染

`ButtonPaintState(hover, pressed, focused, disabled)` 驱动四态绘制：
hover 提亮、pressed 压暗、focused 显示键盘焦点环（仅 `TabFocusReason` 触发，
鼠标点击不显示）、disabled 降饱和。动画走 PySide6 `Property(float)`，符合宪法。

## 主题

颜色全部取自 `theme_manager.get_color(...)` / `Color` 常量，主题切换自动重绘。
`setStyleSheet` 仅用于屏蔽原生焦点虚线框（宪法白名单之一）。

## 测试

`tests/unit/components/test_button.py` 覆盖枚举解析、尺寸解析、创建默认、焦点属性、
ellipsis 开关、loading API；`tests/unit/test_components_smoke.py` 覆盖实例化。
