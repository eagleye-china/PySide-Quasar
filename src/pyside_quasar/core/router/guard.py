# src/pyside_quasar/core/router/guard.py
"""路由守卫：真实可组合的前置/后置守卫（对标 Quasar router guard）。"""
from __future__ import annotations

from collections.abc import Callable


class RouteGuard:
    """路由守卫集合：beforeEach / afterEach，返回 bool 决定是否放行。"""

    def __init__(self):
        self._before: list[Callable[[str, str], bool]] = []
        self._after: list[Callable[[str], None]] = []

    def before_each(self, guard: Callable[[str, str], bool]) -> None:
        self._before.append(guard)

    def after_each(self, hook: Callable[[str], None]) -> None:
        self._after.append(hook)

    def can_navigate(self, from_route: str, to_route: str) -> bool:
        return all(guard(from_route, to_route) for guard in self._before)

    def notify(self, route: str) -> None:
        for hook in self._after:
            hook(route)


__all__ = ["RouteGuard"]
