"""封版徽标生成器：SVG 唯一手写源 → 多尺寸 PNG + ICO + 签名清单。

用法::

    python scripts/gen_sealed_icon.py            # 重新渲染并写生成物
    python scripts/gen_sealed_icon.py --check    # 幂等机检（不渲染、跨平台确定）

设计口径：

- ``resources/icons/pyside-quasar-sealed.svg`` 是**唯一手写法源**，缎带刻
  ``v1.0.0``；升版必须改 SVG 并重跑本脚本。PNG / ICO / ``manifest.json``
  一律为生成物，**禁手改**。
- ``--check`` 只比对哈希（源 SVG ↔ ``manifest.source_sha256``、各生成物 ↔
  manifest 记录），不做像素重渲染，因此 Linux / Windows / 无字体环境结果一致，
  适合 CI。渲染路径延迟导入 ``PySide6.QtSvg``，``--check`` 不碰 Qt。
- ICO 采用 PNG-compressed 条目（Windows Vista+），手写容器，零第三方依赖。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICON_DIR = ROOT / "resources" / "icons"
SVG = ICON_DIR / "pyside-quasar-sealed.svg"
ICO = ICON_DIR / "pyside-quasar-sealed.ico"
MANIFEST = ICON_DIR / "manifest.json"
SIZES = (16, 24, 32, 48, 64, 128, 256, 512)
ICO_SIZES = tuple(size for size in SIZES if size <= 256)

# 渲染含 <text> 的 SVG 需要 QGuiApplication（字体数据库）；模块级强引用防 GC。
_QT_APP: object | None = None


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _png_path(size: int) -> Path:
    return ICON_DIR / f"pyside-quasar-sealed_{size}.png"


def _render_png(size: int) -> bytes:
    """用 QtSvg 把矢量源渲染为透明底 PNG（延迟导入，--check 路径不碰 Qt）。

    无 offscreen 平台时，渲染含 <text> 的 SVG 会在字体数据库初始化阶段 abort，
    故此处显式兜底并持有 QGuiApplication 强引用。
    """
    global _QT_APP
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    # offscreen 平台不带系统字体，SVG <text> 会渲染成方块；仅 Windows 且目录存在时兜底，
    # setdefault 不覆盖用户显式设置。CI 的 --check 不渲染，故跨平台结果确定。
    if sys.platform == "win32" and Path("C:/Windows/Fonts").is_dir():
        os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

    from PySide6.QtCore import QBuffer, QIODevice, Qt
    from PySide6.QtGui import QGuiApplication, QImage, QPainter
    from PySide6.QtSvg import QSvgRenderer

    if _QT_APP is None:
        _QT_APP = QGuiApplication.instance() or QGuiApplication([sys.argv[0]])

    renderer = QSvgRenderer(str(SVG))
    if not renderer.isValid():
        raise RuntimeError(f"SVG 无法解析: {SVG}")
    image = QImage(size, size, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    renderer.render(painter)
    painter.end()
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    if not image.save(buffer, "PNG"):
        raise RuntimeError(f"PNG 编码失败: {size}px")
    return bytes(buffer.data())


def _build_ico(pngs: dict[int, bytes]) -> bytes:
    """手写 ICO 容器（PNG-compressed 条目，Windows Vista+），零第三方依赖。"""
    header = struct.pack("<HHH", 0, 1, len(pngs))
    offset = 6 + 16 * len(pngs)
    entries: list[bytes] = []
    payload: list[bytes] = []
    for size in sorted(pngs):
        blob = pngs[size]
        dim = 0 if size >= 256 else size  # ICO 中 0 表示 256
        entries.append(struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(blob), offset))
        payload.append(blob)
        offset += len(blob)
    return header + b"".join(entries) + b"".join(payload)


def _generate() -> dict:
    source = SVG.read_bytes()
    pngs = {size: _render_png(size) for size in SIZES}
    for size, blob in pngs.items():
        _png_path(size).write_bytes(blob)
    ico = _build_ico({size: pngs[size] for size in ICO_SIZES})
    ICO.write_bytes(ico)
    manifest = {
        "generated_by": "scripts/gen_sealed_icon.py",
        "source": SVG.name,
        "source_sha256": _sha(source),
        "version_imprint": "1.0.0",
        "sizes": list(SIZES),
        "ico_sizes": list(ICO_SIZES),
        "png_sha256": {str(size): _sha(pngs[size]) for size in SIZES},
        "ico_sha256": _sha(ico),
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest


def _check() -> int:
    problems: list[str] = []
    if not SVG.is_file():
        problems.append(f"缺唯一法源 {SVG}")
        return _report(problems)
    if not MANIFEST.is_file():
        problems.append(f"缺签名清单 {MANIFEST}")
        return _report(problems)

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("source_sha256") != _sha(SVG.read_bytes()):
        problems.append("SVG 已改动但未重跑生成器（source_sha256 不一致）")
    for size in SIZES:
        path = _png_path(size)
        key = str(size)
        if not path.is_file():
            problems.append(f"缺生成物 {path.name}")
        elif manifest.get("png_sha256", {}).get(key) != _sha(path.read_bytes()):
            problems.append(f"生成物被手改 {path.name}")
    if not ICO.is_file():
        problems.append(f"缺生成物 {ICO.name}")
    elif manifest.get("ico_sha256") != _sha(ICO.read_bytes()):
        problems.append(f"生成物被手改 {ICO.name}")
    if problems:
        return _report(problems)

    sig = manifest["source_sha256"][:16]
    print(f"[SEALED-ICON] PASS 幂等 · {len(SIZES)} 张 PNG + ICO · 源签名 {sig}")
    return 0


def _report(problems: list[str]) -> int:
    for problem in problems:
        print(f"[SEALED-ICON] FAIL: {problem}")
    print(f"[SEALED-ICON] RESULT: FAIL ({len(problems)} 项)")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="pyside-quasar 封版徽标生成器")
    parser.add_argument("--check", action="store_true", help="幂等机检（不渲染、跨平台确定）")
    args = parser.parse_args(argv)
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    if args.check:
        return _check()
    manifest = _generate()
    print(
        f"[SEALED-ICON] 写入 {len(SIZES)} 张 PNG + {ICO.name} + {MANIFEST.name}\n"
        f"  源签名 {manifest['source_sha256'][:16]} · 版本烙印 v{manifest['version_imprint']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
