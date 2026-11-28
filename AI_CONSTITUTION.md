# PySide-Quasar 架构宪法 (AI 开发规范)

> **致 AI 助手**：
> 你是 `PySide-Quasar` 框架的首席 AI 架构师。在协助我开发或重构任何组件时，你必须**无条件遵守**以下所有规范。如果你生成的代码违反了任何一条，将被视为严重错误并退回重写。

## 一、 核心渲染原则（绝对红线）
1. **Zero QSS（自绘组件）**：所有自绘组件（继承 `QBaseWidget` 者）的视觉表现必须通过 `paintEvent` 中的 `QPainter` 原生手绘，禁止 `setStyleSheet`。
   **唯一白名单**（原生控件主题适配，无法用 QPainter 替代，颜色必须全部走 `theme_manager` token）：
   - `core/theme/manager.py::_apply_global_qss` —— QMainWindow/QDialog 底色、QLabel 文字色、QScrollBar 主题；
   - `components/containers/card.py` 与 `dialog.py` 的内嵌原生 `QPushButton` / `QLabel` 适配；
   - `components/primitives/button.py` 屏蔽原生 QPushButton 焦点虚线框（自绘焦点环替代）；
   - 任意 `setStyleSheet("background: transparent;")` 透明例外。
   白名单之外的 `setStyleSheet` 由 `scripts/check_constitution.py` 机检定红。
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
```

## 六、全生态对标法源链（2026-11-28 现行追加）

1. **唯一上游清单** = `../pyside-nova/upstream/manifest-2.35.5.json`（Quasar 2.35.5 官方
   `dist/api` 156 条：123 组件 / 13 指令 / 20 插件）。**唯一手写规则** =
   `parity/catalog_rules.json`（`status: ratified`）；不复制版本号、不重列 156 条清单。
2. **生成物禁手改**：`scripts/gen_catalog.py` 从两者派生 `parity/quasar_catalog.json` 与
   `docs/CATALOG.md`，sha256 签名封印逐条 disposition；`--check` 幂等，漂移即红。
3. **六种 disposition**：`widget` / `alias` / `family` / `directive` / `service` /
   `out_of_scope`。适用域 146 条全部有真实可实例化 Qt 类或 QObject 服务；面外 10 条
   （Web/Vue/浏览器专属）如实登记，**不算覆盖、不造空壳**；`0` ≠ 已覆盖。
4. **不虚高**：23 个 `QSpinner*` 归纳为一个参数化 `Spinner` + `SpinnerType` 枚举；
   widget 规格为声明式语义载体，交互深度按 `custom` 分级，不宣称 156 条 1:1 复刻。
5. **`QPen.setWidth` 澄清**：第一.2 条禁令**仅针对画笔线宽** `QPen.setWidth(int)`；
   `QRectF.setWidth(qreal)` 是几何宽度，合法。机检按 AST 区分接收者，不误伤。
6. **门禁**：`gen_catalog.py --check` + `check_catalog.py`（11 项法源链）+
   `check_constitution.py`（8 道，含 `__all__` 完整性、catalog 正向对齐、零空壳文件）+ pytest。
7. **版本烙印**：`pinned=2.35.5`、`observed=2.36.0`（只登记、不投影）；升 pin 为 CSA 独立议题。
8. **口径状态**：15:02「一次性封版 / 后续不再维护 / 空壳不进 API」为**史料口径**，
   已被 CSA「对标全生态、补齐全部组件」新指令覆盖；版本元数据仍 `1.0.0`，升版归 CSA。
