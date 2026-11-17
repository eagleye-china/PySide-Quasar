# PySide-Quasar 架构宪法 (AI 开发规范)

> **致 AI 助手**：
> 你是 `PySide-Quasar` 框架的首席 AI 架构师。在协助我开发或重构任何组件时，你必须**无条件遵守**以下所有规范。如果你生成的代码违反了任何一条，将被视为严重错误并退回重写。

## 一、 核心渲染原则（绝对红线）
1. **Zero QSS**：绝对禁止使用任何 `setStyleSheet`（除了极少数用于背景透明的例外）。所有的 UI 表现必须通过 `paintEvent` 中的 `QPainter` 原生手绘。
2. **高 DPI 完美适配**：
   - 仅使用逻辑像素（Logical Pixels）计算尺寸。
   - 画笔宽度必须使用 `QPen.setWidthF(float)`，严禁使用 `setWidth(int)`，防止高 DPI 下线条消失或变细。
   - 严禁手动除以 `devicePixelRatioF()`（除非是在创建离屏 `QPixmap` 时）。
3. **性能优先**：不要在 `paintEvent` 中进行耗时的计算（如重新生成复杂的几何路径、加载大图等），应该将其缓存到私有变量中。

## 二、 架构与继承规范
1. **基类继承**：所有 UI 组件必须继承自 `QBaseWidget`（框架内部封装了主题监听的基类），并搭配 `QuasarWidgetMixin`。
2. **组合优于继承**：严禁使用任何 Mixin（如已废弃的 `BadgeMixin`）。如果需要角标，请调用 `Badge.attach_to(target_widget, ...)`。
3. **主题响应**：严禁在代码中硬编码任何主题色（如 `#1976D2`）。必须通过 `theme_manager.get_color("primary")` 等方法获取颜色，并重写 `_on_theme_changed` 钩子实现主题切换时的自动重绘。

## 三、 动画与事件拦截
1. **动画属性**：使用 `QPropertyAnimation` 时，必须使用 PySide6 原生的 `Property(float)`，**绝对禁止**使用 Python 自带的 `@property`，否则动画无法生效。
2. **焦点机制**：焦点环（Focus Ring）的显示必须基于 `event.reason() == Qt.FocusReason.TabFocusReason`（仅键盘 Tab 切入时显示，鼠标点击时不显示）。
3. **防御性编程**：任何信号的 `disconnect()` 操作必须包裹在 `try...except (RuntimeError, TypeError)` 中，防止 C++ 对象已销毁导致的崩溃。

## 四、 公共 API 与导出规范
1. **内部类隔离**：任何不需要暴露给用户的内部辅助类（如绘制的状态结构体、内部枚举等），**必须在类定义的正上方一行加上 `# export-ignore` 注释**，防止被自动化工具导出到顶层的 `__init__.py` 中污染 API。
2. **命名规范**：对外暴露的方法使用驼峰命名（如 `setChecked`, `setText`），Qt 重写方法保持原样（如 `paintEvent`），私有成员使用单下划线（如 `self._progress`）。
3. **类型注解**：所有函数必须包含完整的 Type Hints（如 `def setText(self, text: str) -> None:`）。

## 五、 代码示例（请严格模仿此风格）
```python
from PySide6.QtCore import Property, QRectF
from ...core.base import QBaseWidget

# export-ignore
@dataclass
class MyInternalState:
    hover: bool
    pressed: bool

class MyComponent(QBaseWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._progress = 0.0

    # 必须使用 Property
    def _get_progress(self) -> float:
        return self._progress

    def _set_progress(self, val: float) -> None:
        self._progress = val
        self.update()

    progress = Property(float, _get_progress, _set_progress)

    def paintEvent(self, event):
        painter = QPainter(self)
        # 所有的绘制逻辑写在这里