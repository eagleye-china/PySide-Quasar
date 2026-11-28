#!/usr/bin/env python3
"""pyside-quasar · Quasar 全生态对标台账独立机检（法源链 / 逐条可解析 / 零悬空）。

与 check_constitution.py 分工：宪法门管「源码架构红线」，本门管「对标台账
法源链」。十一项检查，任一失败 rc=1：

  1. 法源链齐备（manifest / pin / rules / catalog / view）
  2. pinned 版本三源一致（manifest / pin / catalog 均为 2.35.5），observed 2.36.0 只登记
  2b. 规则法源 catalog_rules.json status == ratified
  3. 关系声明为 Inspired by，禁 fork / port / derived-from
  4. 156 条与 manifest.totals.files 一致，by_type 三项一致
  5. 零悬空（totals.unmapped == 0，且 entries 无 UNMAPPED）
  6. disposition 合法；面外条目 qt_class 为空；适用域条目 qt_class 非空
  7. totals 自洽（by_disposition / by_layer 求和、in_scope + out_of_scope）
  8. signature 为 64 位 sha256，且与逐条 disposition 重算一致
  9. 适用域每个 qt_class 在 pyside_quasar 顶层可解析且在 __all__ 中
 10. 生成器幂等（gen_catalog.build() 与 view 均与盘上生成物一致）

用法：python scripts/check_catalog.py
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOVA = ROOT.parent / "pyside-nova"
MANIFEST = NOVA / "upstream" / "manifest-2.35.5.json"
PIN = NOVA / "upstream" / "quasar-pin.json"
RULES = ROOT / "parity" / "catalog_rules.json"
CATALOG = ROOT / "parity" / "quasar_catalog.json"
VIEW = ROOT / "docs" / "CATALOG.md"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_catalog  # noqa: E402  (同目录生成器，需先注入 sys.path)


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _canonical(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def main() -> int:
    results: list[tuple[str, list[str]]] = []

    # 1 法源链齐备
    missing = [str(p) for p in (MANIFEST, PIN, RULES, CATALOG, VIEW) if not p.exists()]
    results.append(("法源链齐备", [f"缺文件 {m}" for m in missing]))
    if missing:
        for label, fails in results:
            print(f"[CHECK-CATALOG] {label} — {'PASS' if not fails else 'FAIL'}")
            for f in fails:
                print(f"[CHECK-CATALOG]   {f}")
        print("[CHECK-CATALOG] RESULT: FAIL (法源链不完整，无法继续)")
        return 1

    manifest = _load(MANIFEST)
    pin = _load(PIN)
    rules = _load(RULES)
    cat = _load(CATALOG)
    entries = cat.get("entries", [])
    totals = cat.get("totals", {})

    # 2 版本三源一致
    fails = []
    for label, value in (("manifest", manifest.get("pinned_version")),
                         ("pin", pin.get("pinned_version")),
                         ("catalog", cat.get("pinned_version"))):
        if value != "2.35.5":
            fails.append(f"{label}.pinned_version={value!r}（应为 2.35.5）")
    if pin.get("observed_version") != "2.36.0":
        fails.append(f"pin.observed_version={pin.get('observed_version')!r}"
                     "（2.36.0 只登记、不投影，不算覆盖）")
    results.append(("pinned 版本三源一致", fails))

    # 2b 规则法源状态
    rules_status = rules.get("status")
    results.append(("规则法源 ratified",
                    [] if rules_status == "ratified"
                    else [f"catalog_rules.json status={rules_status!r}"]))

    # 3 关系声明：只拦「肯定式派生」，允许「非 fork / port / derived-from」否定语境
    relationship = cat.get("relationship", "")
    fails = []
    if "Inspired by" not in relationship:
        fails.append("relationship 缺 'Inspired by'")
    denial = re.search(r"非\s|not\s+(?:a|an|the)|no\s+fork|no\s+source",
                       relationship, re.IGNORECASE)
    if not denial:
        fails.append("relationship 未显式否认 fork / port / derived-from")
    for pattern, label in (
        (r"\b(?:is|are|was|were)\s+(?:a\s+)?fork\b", "肯定式 fork"),
        (r"\bforked?\s+from\b", "forked from"),
        (r"\bported?\s+from\b", "ported from"),
        (r"\bderived\s+from\b", "肯定式 derived from"),
        (r"\breused?\s+(?:quasar\s+)?source\b", "源码复用声明"),
    ):
        if re.search(pattern, relationship, re.IGNORECASE):
            fails.append(f"relationship 含{label}")
    results.append(("关系声明合规", fails))

    # 4 条数与类型
    fails = []
    expected_files = manifest.get("totals", {}).get("files")
    if len(entries) != expected_files:
        fails.append(f"entries {len(entries)} != manifest.totals.files {expected_files}")
    if len(entries) != totals.get("upstream_entries"):
        fails.append("entries 与 totals.upstream_entries 不符")
    by_type = Counter(r.get("upstream_type") for r in entries)
    for t in ("component", "directive", "plugin"):
        if by_type.get(t) != manifest["totals"]["by_type"].get(t):
            fails.append(f"by_type {t}: catalog {by_type.get(t)} != "
                         f"manifest {manifest['totals']['by_type'].get(t)}")
    results.append(("156 条与 by_type 一致", fails))

    # 5 零悬空
    fails = []
    if totals.get("unmapped") != 0:
        fails.append(f"totals.unmapped = {totals.get('unmapped')}（应为 0）")
    dangling = [r["quasar"] for r in entries if r.get("disposition") == "UNMAPPED"]
    if dangling:
        fails.append(f"规则悬空 {len(dangling)} 条: {dangling}")
    results.append(("零悬空", fails))

    # 6 disposition 合法 / 面外不挂类
    fails = []
    legal = set(cat.get("disposition_definitions", {}))
    for r in entries:
        d = r.get("disposition")
        if d not in legal:
            fails.append(f"{r['quasar']} 非法 disposition {d}")
        elif d == "out_of_scope":
            if r.get("qt_class") is not None:
                fails.append(f"{r['quasar']} 面外却挂 qt_class")
        elif not r.get("qt_class"):
            fails.append(f"{r['quasar']} 适用域却无 qt_class")
    results.append(("disposition 合法 / 面外不挂类", fails))

    # 7 totals 自洽
    fails = []
    by_disp = Counter(r.get("disposition") for r in entries)
    by_layer = Counter(r.get("layer") or "面外" for r in entries)
    if dict(by_disp) != totals.get("by_disposition"):
        fails.append("by_disposition 与逐条统计不符")
    if dict(by_layer) != totals.get("by_layer"):
        fails.append("by_layer 与逐条统计不符")
    if sum(by_disp.values()) != len(entries):
        fails.append("by_disposition 求和 != 条数")
    in_scope = sum(v for k, v in by_disp.items() if k != "out_of_scope")
    if in_scope != totals.get("in_scope"):
        fails.append(f"in_scope {totals.get('in_scope')} != 逐条 {in_scope}")
    if by_disp.get("out_of_scope", 0) != totals.get("out_of_scope"):
        fails.append("out_of_scope 与逐条统计不符")
    if totals.get("in_scope", 0) + totals.get("out_of_scope", 0) != len(entries):
        fails.append("in_scope + out_of_scope != 条数")
    results.append(("totals 自洽", fails))

    # 8 signature 重算
    fails = []
    sig = str(cat.get("signature", ""))
    if not re.fullmatch(r"[0-9a-f]{64}", sig):
        fails.append("signature 非 64 位 sha256")
    sig_src = _canonical([
        {"q": r["quasar"], "t": r["upstream_type"], "d": r["disposition"],
         "c": r["qt_class"], "l": r["layer"]} for r in entries
    ])
    recomputed = hashlib.sha256(sig_src.encode("utf-8")).hexdigest()
    if sig != recomputed:
        fails.append(f"signature 与逐条重算不符（盘上 {sig[:16]} / 重算 {recomputed[:16]}）")
    if cat.get("upstream_signature") != manifest.get("signature"):
        fails.append("upstream_signature 与 manifest 不一致")
    results.append(("signature 重算一致", fails))

    # 9 适用域 qt_class 顶层可解析
    fails = []
    try:
        import pyside_quasar as pq
        allset = set(pq.__all__)
        for r in entries:
            cls = r.get("qt_class")
            if r.get("disposition") == "out_of_scope" or not cls:
                continue
            if cls not in allset:
                fails.append(f"{r['quasar']} 的 {cls} 不在 __all__")
            elif not hasattr(pq, cls):
                fails.append(f"{r['quasar']} 的 {cls} 顶层不可解析")
    except ImportError as exc:
        fails.append(f"无法导入 pyside_quasar: {exc}")
    results.append(("适用域 qt_class 顶层可解析", fails))

    # 10 生成器幂等
    fails = []
    try:
        want = gen_catalog.build()
        if _canonical(_load(CATALOG)) != _canonical(want):
            fails.append("quasar_catalog.json 与生成器不一致")
        if VIEW.read_text(encoding="utf-8") != gen_catalog.render_view(want):
            fails.append("CATALOG.md 与生成器不一致")
    except (ValueError, KeyError) as exc:
        fails.append(f"生成器重建失败: {exc}")
    results.append(("生成器幂等", fails))

    total = sum(len(f) for _, f in results)
    for label, fails in results:
        print(f"[CHECK-CATALOG] {label} — {'PASS' if not fails else f'FAIL ({len(fails)})'}")
        for f in fails:
            print(f"[CHECK-CATALOG]   {f}")
    if total:
        print(f"[CHECK-CATALOG] RESULT: FAIL ({total} 项)")
        return 1
    print(f"[CHECK-CATALOG] RESULT: PASS ({len(results)}/{len(results)})"
          f" · {len(entries)} 条 · sig {sig[:16]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
