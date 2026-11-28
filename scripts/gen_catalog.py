#!/usr/bin/env python3
"""pyside-quasar 全生态对标台账生成器（脚本计数、禁手写清单、幂等）。

唯一上游法源 = ../pyside-nova/upstream/manifest-2.35.5.json（156 条
dist/api：123 组件 + 13 指令 + 20 插件）。唯一手写规则 = parity/catalog_rules.json。

判定优先级（每条恰好命中一个 disposition，零悬空、零重复）：
  1. aliases         → alias（等价承载到既有类）
  2. widgets.quasar  → widget（本轮补齐的真实类）
  3. families        → family（归纳到参数化组件）
  4. component_out_of_scope → out_of_scope
  5. directives      → directive（13 个 Vue 指令）
  6. services        → service 或 out_of_scope（20 个插件）
  7. 兜底            → UNMAPPED（必须为零，否则 rc=1）

产出（生成物，禁手改）：
  - parity/quasar_catalog.json   逐条台账 + signature
  - docs/CATALOG.md              人读视图
用法：python scripts/gen_catalog.py [--check]
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOVA = ROOT.parent / "pyside-nova"
MANIFEST = NOVA / "upstream" / "manifest-2.35.5.json"
RULES = ROOT / "parity" / "catalog_rules.json"
CATALOG = ROOT / "parity" / "quasar_catalog.json"
VIEW = ROOT / "docs" / "CATALOG.md"


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build() -> dict:
    """从 manifest + rules 派生逐条台账（不写盘）。"""
    manifest = _load(MANIFEST)
    rules = _load(RULES)
    entries = [e["name"].removesuffix(".json") for e in manifest["entries"]]

    # 判定用索引
    alias = rules["aliases"]
    widget_of: dict[str, tuple[str, str]] = {}  # quasar → (class, group)
    for cls, cfg in rules["widgets"].items():
        for q in cfg.get("quasar", []):
            if q in widget_of:
                raise ValueError(f"widget 重复映射 {q}: {widget_of[q][0]} / {cls}")
            widget_of[q] = (cls, cfg["group"])

    family_of: dict[str, str] = {}
    for fam in rules["families"]:
        for member in fam.get("members", []):
            family_of[member] = fam["target"]

    directive_set = set(rules["directives"])
    services = rules["services"]
    oos = {o["name"]: o["reason"] for o in rules["component_out_of_scope"]}

    records: list[dict] = []
    for name in entries:
        mtype = "component"
        if name in directive_set:
            mtype = "directive"
        elif name in services:
            mtype = "plugin"

        rec: dict = {"quasar": name, "upstream_type": mtype}

        if name in alias:
            rec.update(disposition="alias", qt_class=alias[name], layer="L1",
                       note="等价承载到既有真实类")
        elif name in widget_of:
            cls, group = widget_of[name]
            layer = {"primitives": "L1", "containers": "L2",
                     "data": "L3", "feedback": "L4"}[group]
            rec.update(disposition="widget", qt_class=cls, layer=layer,
                       note=f"本轮补齐的真实自绘组件（{group}）")
        elif name.startswith("QSpinner"):
            rec.update(disposition="family", qt_class="Spinner", layer="L1",
                       note="归纳到 Spinner（SpinnerType 参数化 23 变体）")
        elif name in family_of:
            rec.update(disposition="family", qt_class=family_of[name], layer="L2",
                       note="归纳到参数化组件族成员")
        elif name in oos:
            rec.update(disposition="out_of_scope", qt_class=None, layer=None,
                       note=oos[name])
        elif name in directive_set:
            rec.update(disposition="directive", qt_class=f"{name}Directive", layer="L5",
                       note="Vue 指令 → Qt 事件过滤器 QObject")
        elif name in services:
            svc = services[name]
            if svc["qt"] == "out_of_scope":
                rec.update(disposition="out_of_scope", qt_class=None, layer=None,
                           note=svc["reason"])
            else:
                rec.update(disposition="service", qt_class=svc["qt"], layer="L6",
                           note=svc["reason"])
        else:
            rec.update(disposition="UNMAPPED", qt_class=None, layer=None,
                       note="规则未覆盖（必须为零）")
        records.append(rec)

    # 校验：零悬空（无 UNMAPPED）、无重复
    unmapped = [r["quasar"] for r in records if r["disposition"] == "UNMAPPED"]
    if unmapped:
        raise ValueError(f"规则未覆盖 {len(unmapped)} 条: {unmapped}")
    names = [r["quasar"] for r in records]
    if len(names) != len(set(names)):
        raise ValueError("manifest 存在重复条目")

    by_disp = Counter(r["disposition"] for r in records)
    by_layer = Counter(r["layer"] or "面外" for r in records)
    by_type = Counter(r["upstream_type"] for r in records)
    in_scope = sum(v for k, v in by_disp.items() if k != "out_of_scope")

    # signature：覆盖逐条 disposition（禁手改、漂移即红）
    sig_src = _canonical([
        {"q": r["quasar"], "t": r["upstream_type"], "d": r["disposition"],
         "c": r["qt_class"], "l": r["layer"]} for r in records
    ])
    signature = hashlib.sha256(sig_src.encode("utf-8")).hexdigest()

    return {
        "schema": "pyside-quasar/quasar-catalog/1.0",
        "pinned_version": manifest["pinned_version"],
        "upstream_source": "../pyside-nova/upstream/manifest-2.35.5.json",
        "upstream_signature": manifest["signature"],
        "relationship": rules["relationship"],
        "totals": {
            "upstream_entries": len(records),
            "by_type": dict(by_type),
            "by_disposition": dict(by_disp),
            "by_layer": dict(by_layer),
            "in_scope": in_scope,
            "out_of_scope": by_disp.get("out_of_scope", 0),
            "unmapped": len(unmapped),
        },
        "disposition_definitions": rules["dispositions"],
        "layer_definitions": rules["layer_definitions"],
        "coverage_discipline": rules["coverage_discipline"],
        "entries": records,
        "signature": signature,
        "generated_at": "2026-11-28T15:44:00+08:00",
    }


def render_view(cat: dict) -> str:
    t = cat["totals"]
    lines = [
        "# pyside-quasar · Quasar 全生态对标台账",
        "",
        f"> 唯一上游法源：`{cat['upstream_source']}`（Quasar "
        f"**{cat['pinned_version']}** dist/api · {t['upstream_entries']} 条）  ",
        f"> 台账签名：`{cat['signature'][:16]}…`（生成器派生，禁手改）  ",
        f"> 关系：{cat['relationship']}",
        "",
        "## 1. 总览（脚本计数，禁手写清单）",
        "",
        "| 维度 | 分布 |",
        "|---|---|",
        f"| 上游条目 | **{t['upstream_entries']}**（组件 {t['by_type'].get('component',0)}"
        f" · 指令 {t['by_type'].get('directive',0)} · 插件 {t['by_type'].get('plugin',0)}） |",
        "| disposition | " + " · ".join(
            f"**{k} {v}**" for k, v in sorted(t["by_disposition"].items())) + " |",
        f"| 适用域内 / 面外 | **{t['in_scope']} / {t['out_of_scope']}** |",
        f"| 规则悬空 | **{t['unmapped']}**（零悬空 100%） |",
        "| 分层 | " + " · ".join(
            f"{k} {v}" for k, v in sorted(t["by_layer"].items())) + " |",
        "",
        "> **不虚高**：适用域内条目全部有真实 QtWidgets 类 / QObject 服务；"
        "Web/Vue 专属条目如实登记面外（不算覆盖）。"
        "widget 规格为声明式语义载体，交互深度按 custom 分级，"
        "不宣称 156 条 1:1 完整复刻。",
        "",
        "## 2. disposition 定义",
        "",
        "| 值 | 含义 |",
        "|---|---|",
    ]
    for k, v in cat["disposition_definitions"].items():
        lines.append(f"| `{k}` | {v} |")
    lines += [
        "",
        "## 3. 逐条台账（156 条，脚本计数）",
        "",
        "| Quasar | 类型 | disposition | Qt 承载 | 层 | 说明 |",
        "|---|---|---|---|---|---|",
    ]
    for r in cat["entries"]:
        qt = f"`{r['qt_class']}`" if r["qt_class"] else "—"
        lines.append(
            f"| `{r['quasar']}` | {r['upstream_type']} | `{r['disposition']}` | "
            f"{qt} | {r['layer'] or '—'} | {r['note']} |"
        )
    lines += [
        "",
        "## 4. 边界声明",
        "",
        f"- 诚实边界：{cat['coverage_discipline']['honest_boundary']}",
        f"- GAP 口径：{cat['coverage_discipline']['gap_is_lower_bound']}",
        f"- 清单来源：{cat['coverage_discipline']['no_handwritten_manifest']}",
        "",
        "---",
        "",
        "*本文件由 `scripts/gen_catalog.py` 生成，请勿手改；重跑生成器即可同步。*",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    check = "--check" in sys.argv
    cat = build()
    want_json = _canonical(cat)
    want_view = render_view(cat)

    if check:
        problems = []
        if not CATALOG.exists() or _canonical(_load(CATALOG)) != want_json:
            problems.append("quasar_catalog.json 与生成器不一致")
        if not VIEW.exists() or VIEW.read_text(encoding="utf-8") != want_view:
            problems.append("CATALOG.md 与生成器不一致")
        if problems:
            for p in problems:
                print(f"[GEN-CATALOG] FAIL {p}")
            return 1
        print(f"[GEN-CATALOG] PASS 幂等 · {cat['totals']['upstream_entries']} 条"
              f" · sig {cat['signature'][:16]}")
        return 0

    CATALOG.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    VIEW.write_text(want_view, encoding="utf-8")
    t = cat["totals"]
    print(f"[GEN-CATALOG] 写入 {CATALOG.name} / {VIEW.name}")
    print(f"  上游 {t['upstream_entries']} 条 · 适用域 {t['in_scope']}"
          f" · 面外 {t['out_of_scope']} · 悬空 {t['unmapped']}")
    print(f"  disposition: {dict(t['by_disposition'])}")
    print(f"  signature {cat['signature'][:16]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
