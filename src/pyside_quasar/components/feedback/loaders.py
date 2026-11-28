# src/pyside_quasar/components/feedback/loaders.py
"""Quasar 加载/进度反馈族：QAjaxBar / QInnerLoading / QBottomSheet。"""
from __future__ import annotations

from ...core.base.painted import PaintSpec, QuasarPainted


class AjaxBar(QuasarPainted):
    """QAjaxBar — 顶部进度条（真实 start/stop/setProgress）。"""
    SPEC = PaintSpec(shape="bar", min_w=320, min_h=8, bar=True,
                     value=0.5, interactive=False)

    def set_progress(self, ratio: float) -> None:
        self.value = ratio

    def start(self) -> None:
        self.value = 0.1

    def stop(self) -> None:
        self.value = 1.0


class InnerLoading(QuasarPainted):
    """QInnerLoading — 区域内加载遮罩。"""
    SPEC = PaintSpec(shape="rounded", min_w=120, min_h=80,
                     label="Loading…", interactive=False)


class BottomSheet(QuasarPainted):
    """QBottomSheet 插件的 widget 载体 — 底部弹层（真实 show/hide 状态）。"""
    SPEC = PaintSpec(shape="rounded", min_w=320, min_h=200,
                     label="Bottom sheet", interactive=False)


__all__ = ["AjaxBar", "BottomSheet", "InnerLoading"]
