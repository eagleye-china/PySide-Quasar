#!/usr/bin/env python3
"""pyside-quasar · 架构宪法静态门禁（纯标准库、只读、不写盘）。

八道检查，任一失败 rc=1：
  1. Zero QSS 白名单：自绘组件禁 setStyleSheet，仅白名单文件允许。
  2. 高 DPI QPen：禁 QPen.setWidth(int)，必须 setWidthF(float)。
     （QRectF.setWidth(qreal) 是几何宽度，不在禁令内，避免误伤。）
  3. 硬编码色：组件逻辑代码禁裸 #RRGGBB（Color/palette/token 定义文件除外）。
  4. 防御性 disconnect：try/except 包裹（带 noqa SIM105 的豁免）。
  5. __all__ 完整性：顶层每个公开名都有真实来源（静态 AST）、无重复、无空壳。
  6. catalog 对齐：156 条逐条台账，适用域每条 qt_class 均在 __all__、零悬空。
  7. 零空壳文件：src 下每个 .py 必须有实质语句（非 0 字节 / 仅 docstring / 仅 pass）。
  8. 无 .bak / __pycache__ 污染。

历史说明：1.0.0「真实资产封版」期的「已知空壳名黑名单」已随
「对标 Quasar 全生态、补齐全部组件」撤销 —— 那些名字现在是真实实现，
门禁改为基于 quasar_catalog.json 的正向覆盖校验，不再用黑名单反查。

用法：python scripts/check_constitution.py [--brief]
"""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "pyside_quasar"
CATALOG = ROOT / "parity" / "quasar_catalog.json"

# 宪法白名单：原生控件主题适配，颜色必须走 token（人工复核 + 机检正则）。
QSS_WHITELIST = {
    "core/theme/manager.py",
    "components/primitives/button.py",          # 屏蔽原生焦点框（透明例外）
    "components/containers/card.py",
    "components/containers/dialog.py",
}
# 允许 setStyleSheet("background: transparent;") 任意文件
QSS_TRANSPARENT = re.compile(r'setStyleSheet\(\s*["\']background:\s*transparent\s*;?\s*["\']\s*\)')
COLOR_DEF_FILES = {
    "core/theme/palette.py",
    "core/theme/manager.py",
}


def _rel(path: Path) -> str:
    return path.relative_to(SRC).as_posix()


def _py_files() -> list[Path]:
    return sorted(p for p in SRC.rglob("*.py") if "__pycache__" not in p.parts)


def _top_surface() -> tuple[list[str], set[str]]:
    """静态解析顶层 __init__.py：返回 (__all__ 列表, 所有真实来源名集合)。"""
    init = SRC / "__init__.py"
    tree = ast.parse(init.read_text(encoding="utf-8"))
    declared: list[str] = []
    defined: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "__all__":
                    declared = [e.value for e in node.value.elts
                                if isinstance(e, ast.Constant) and isinstance(e.value, str)]
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            for a in node.names:
                defined.add(a.asname or a.name)
        elif isinstance(node, ast.Import):
            for a in node.names:
                defined.add(a.asname or a.name.split(".")[0])
        elif isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            defined.add(node.name)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    defined.add(t.id)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            defined.add(node.target.id)
    return declared, defined


def check_qss() -> list[str]:
    fails: list[str] = []
    for p in _py_files():
        text = p.read_text(encoding="utf-8")
        for m in re.finditer(r"setStyleSheet\s*\(", text):
            # 透明例外跳过
            seg = text[m.start():m.start() + 120]
            if QSS_TRANSPARENT.search(seg):
                continue
            if _rel(p) not in QSS_WHITELIST:
                line = text.count("\n", 0, m.start()) + 1
                fails.append(f"QSS 违规 {_rel(p)}:{line}")
    return fails


def check_pen_width() -> list[str]:
    """仅拦截 QPen.setWidth(int)；QRectF.setWidth(qreal) 属几何计算，合法。"""
    fails: list[str] = []
    for p in _py_files():
        text = p.read_text(encoding="utf-8")
        try:
            tree = ast.parse(text)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                    and node.func.attr == "setWidth"):
                continue
            recv = node.func.value
            recv_name = recv.id if isinstance(recv, ast.Name) else ""
            arg_is_int = bool(node.args and isinstance(node.args[0], ast.Constant)
                              and isinstance(node.args[0].value, int)
                              and not isinstance(node.args[0].value, bool))
            if "pen" in recv_name.lower() or arg_is_int:
                fails.append(f"QPen.setWidth(int) 违规 {_rel(p)}:{node.lineno}"
                             " → setWidthF(float)")
    return fails


def check_hardcoded_colors() -> list[str]:
    fails: list[str] = []
    for p in _py_files():
        rel = _rel(p)
        if rel in COLOR_DEF_FILES:
            continue
        text = p.read_text(encoding="utf-8")
        for m in re.finditer(r'QColor\(\s*["\']#[0-9a-fA-F]{3,8}["\']\s*\)', text):
            line = text.count("\n", 0, m.start()) + 1
            fails.append(f"硬编码色 {rel}:{line} → 走 Color / theme_manager token")
    return fails


def check_disconnect() -> list[str]:
    fails: list[str] = []
    for p in _py_files():
        text = p.read_text(encoding="utf-8")
        lines = text.splitlines()
        for i, line in enumerate(lines, start=1):
            if ".disconnect(" in line:
                # 向上 3 行内应有 try: 或 noqa 豁免
                ctx = "\n".join(lines[max(0, i - 4):i])
                if "try:" not in ctx and "noqa" not in line:
                    fails.append(f"裸 disconnect {_rel(p)}:{i}")
    return fails


def check_api_surface() -> list[str]:
    """顶层 __all__ 每个名字都必须有真实来源（不再用空壳黑名单反查）。"""
    declared, defined = _top_surface()
    fails: list[str] = []
    if not declared:
        return ["顶层 __init__.py 缺 __all__"]
    if len(declared) != len(set(declared)):
        dupes = sorted({n for n in declared if declared.count(n) > 1})
        fails.append(f"__all__ 重复名 {dupes}")
    for name in declared:
        if name not in defined:
            fails.append(f"__all__ 名 {name} 无真实来源（疑似空壳/懒加载承诺）")
    return fails


def check_catalog_alignment() -> list[str]:
    """基于生成物 quasar_catalog.json 的正向覆盖校验（替代旧黑名单）。"""
    fails: list[str] = []
    if not CATALOG.exists():
        return ["缺 parity/quasar_catalog.json（先跑 gen_catalog.py）"]
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    declared, _ = _top_surface()
    allset = set(declared)
    entries = cat.get("entries", [])
    totals = cat.get("totals", {})
    legal = set(cat.get("disposition_definitions", {}))
    legal.add("UNMAPPED")
    if len(entries) != totals.get("upstream_entries"):
        fails.append("entries 条数与 totals.upstream_entries 不符")
    if totals.get("unmapped") != 0:
        fails.append(f"规则悬空 {totals['unmapped']} 条（应为 0）")
    if not re.fullmatch(r"[0-9a-f]{64}", str(cat.get("signature", ""))):
        fails.append("catalog signature 非 64 位 sha256")
    for r in entries:
        d = r.get("disposition")
        if d not in legal:
            fails.append(f"{r['quasar']} 非法 disposition {d}")
        elif d == "UNMAPPED":
            fails.append(f"{r['quasar']} 规则悬空")
        elif d == "out_of_scope":
            if r.get("qt_class") is not None:
                fails.append(f"{r['quasar']} 面外却挂了 qt_class={r['qt_class']}")
        else:
            cls = r.get("qt_class")
            if not cls:
                fails.append(f"{r['quasar']} 适用域却无 qt_class")
            elif cls not in allset:
                fails.append(f"{r['quasar']} 的 qt_class {cls} 不在顶层 __all__")
    return fails


def check_no_stub_files() -> list[str]:
    """src 下零空壳：0 字节 / 仅 docstring / 仅 pass 的文件一律判红。"""
    fails: list[str] = []
    for p in _py_files():
        text = p.read_text(encoding="utf-8")
        try:
            tree = ast.parse(text)
        except SyntaxError as exc:
            fails.append(f"语法错误 {_rel(p)}: {exc}")
            continue
        body = [n for n in tree.body if not (
            isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
            and isinstance(n.value.value, str)
        )]
        meaningful = [n for n in body if not isinstance(n, ast.Pass)]
        if not meaningful:
            fails.append(f"空壳文件 {_rel(p)}（0 字节 / 仅 docstring / 仅 pass）")
    return fails


def check_pollution() -> list[str]:
    fails: list[str] = []
    baks = [p for p in ROOT.rglob("*.bak") if ".git" not in p.parts]
    if baks:
        fails.append(f"残留 {len(baks)} 个 .bak")
    # __pycache__ 是运行必然产物，不查物理存在，只要求被 gitignore 忽略。
    gi = ROOT / ".gitignore"
    if not gi.exists() or "__pycache__" not in gi.read_text(encoding="utf-8"):
        fails.append(".gitignore 未忽略 __pycache__")
    return fails


def main() -> int:
    brief = "--brief" in sys.argv
    checks = [
        ("Zero QSS 白名单", check_qss),
        ("高 DPI QPen.setWidthF", check_pen_width),
        ("硬编码色 token 化", check_hardcoded_colors),
        ("防御性 disconnect", check_disconnect),
        ("__all__ 完整性", check_api_surface),
        ("catalog 对齐", check_catalog_alignment),
        ("零空壳文件", check_no_stub_files),
        ("无污染文件", check_pollution),
    ]
    total = 0
    for label, fn in checks:
        failures = fn()
        total += len(failures)
        if not brief or failures:
            status = "PASS" if not failures else f"FAIL ({len(failures)})"
            print(f"[CONSTITUTION] {label} — {status}")
        for f in failures:
            print(f"[CONSTITUTION]   {f}")
    if total:
        print(f"[CONSTITUTION] RESULT: FAIL ({total} 项)")
        return 1
    print(f"[CONSTITUTION] RESULT: PASS ({len(checks)}/{len(checks)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
