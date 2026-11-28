# 快速开始

## 安装

```bash
pip install pyside-quasar==1.0.0
```

依赖 `PySide6>=6.6`，Python `>=3.10`。

## 最小应用

```python
import sys
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget
from pyside_quasar import Button, Card, theme_manager, Color

app = QApplication(sys.argv)

root = QWidget()
layout = QVBoxLayout(root)

btn = Button("点击我")
btn.clicked.connect(lambda: print("clicked"))
layout.addWidget(btn)

card = Card()
layout.addWidget(card)

root.show()
sys.exit(app.exec())
```

## 主题切换

```python
from pyside_quasar import theme_manager, ThemeMode

theme_manager.set_mode(ThemeMode.LIGHT)   # 明色
theme_manager.toggle()                    # 明暗互切
print(theme_manager.get_color("primary")) # 语义 token
```

所有自绘组件监听 `theme_manager.themeChanged`，主题切换后自动重绘，无需手动刷新。

## 组件用法示例

```python
from pyside_quasar import (
    Input, Checkbox, Switch, Radio, Avatar, Badge,
    LineProgress, CircleProgress, Tabs, Dialog, Toast, Tooltip,
)

name = Input()                       # 单行输入
agree = Checkbox("同意条款", checked=True)
push = Switch(checked=True)          # 开关，带过渡动画
opt = Radio("选项 A")                 # 单选
ava = Avatar(text="N")               # 头像
bar = LineProgress(value=35)         # 线性进度
ring = CircleProgress(value=72)      # 环形进度
tabs = Tabs()                        # 页签
dlg = Dialog("标题")                  # 模态对话框
```

`Badge` 采用组合模式，须挂到目标控件：

```python
from PySide6.QtWidgets import QPushButton
from pyside_quasar import Badge

target = QPushButton("消息")
badge = Badge(target, content=3)     # attach，而非独立构造
```

## 组件画廊

```bash
python gallery/gallery.py                 # 打开窗口
python gallery/gallery.py --smoke        # 离屏自检（CI 复用）
python gallery/gallery.py --shot out.png # 导出截图后退出
```

画廊运行时现读 `parity/quasar_catalog.json`（不手写 156 条清单），9 个分组 / 138 张卡片。
窗口与应用图标为 `resources/icons/pyside-quasar-sealed.ico`；Windows 下原生标题栏随主题
同步明/暗（DWM，`utils/window_utils.py`）。仓库根 `PROMPT.md` 为含状态快照的接续提示词。

## 自检

```bash
python scripts/gen_catalog.py --check      # 台账生成器幂等（156 条）
python scripts/gen_sealed_icon.py --check  # 封版徽标生成器幂等
python scripts/check_catalog.py            # 11 项法源链机检
python scripts/check_constitution.py       # 8 道架构宪法门
pytest -q                                 # 无头测试
python gallery/gallery.py --smoke         # 画廊离屏自检（不进事件循环）
ruff check src/ tests/ scripts/ gallery/   # 静态检查
```
