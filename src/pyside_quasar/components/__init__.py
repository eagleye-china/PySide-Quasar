# src/pyside_quasar/components/__init__.py
"""组件包：L1 primitives / L2 containers / L3 data / L4 feedback。

事实源：parity/catalog_rules.json 的 widgets.group 分层。
"""
from . import containers, data, feedback, primitives

__all__ = ["containers", "data", "feedback", "primitives"]
