# src/pyside_quasar/core/validation/validator.py
"""独立值校验器：组合 ValidationRule 对单值做校验（真实返回结果 + 错误列表）。"""
from __future__ import annotations

from .rule import ValidationRule


class Validator:
    """对单个值应用多条规则，返回 (是否通过, 错误消息列表)。"""

    def __init__(self, rules: list[ValidationRule] | None = None):
        self._rules = list(rules or [])

    def add_rule(self, rule: ValidationRule) -> None:
        self._rules.append(rule)

    def validate(self, value: str) -> tuple[bool, list[str]]:
        errors = [rule.message for rule in self._rules if not rule.validator(value)]
        return (not errors, errors)

    @property
    def rule_count(self) -> int:
        return len(self._rules)


__all__ = ["Validator"]
