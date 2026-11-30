# PySide-Quasar 1.0.0

<p align="center">
  <img src="resources/icons/pyside-quasar-sealed.svg"
       alt="pyside-quasar 1.0.0 SEALED emblem" width="168">
</p>

> **Enterprise-grade QtWidgets components inspired by Quasar. Pure QPainter. Zero QSS. High-DPI ready.**

**English** | [简体中文](README_zh.md)

[![PyPI version](https://img.shields.io/pypi/v/pyside-quasar?color=blue&label=PyPI)](https://pypi.org/project/pyside-quasar/)
[![Python Version](https://img.shields.io/pypi/pyversions/pyside-quasar)](https://pypi.org/project/pyside-quasar/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**PySide-Quasar** is an enterprise UI component framework for PySide6, inspired by the design
language of Vue's *Quasar Framework*. It renders every self-drawn component natively with
`QPainter` — **zero QSS dependencies** — avoiding cross-platform style breakage and
high-DPI blurriness. Ideal for industrial control panels, monitoring dashboards, and
data-intensive desktop clients.

> **Current scope — full-ecosystem parity.** Every in-scope member of Quasar **2.35.5**'s
> official `dist/api` (**156 entries**: 123 components + 13 directives + 20 plugins) has a
> real QtWidgets class or `QObject` service. The 10 Web/Vue-only entries are registered as
> out-of-scope rather than faked with stubs. The generated ledger is
> [docs/CATALOG.md](docs/CATALOG.md); its sole upstream source is pyside-nova's ratified
> `manifest-2.35.5.json`.
>
> Version imprint: `pinned = 2.35.5`, `observed = 2.36.0` (registered only, not projected —
> same discipline as pyside-nova).
>
> *Historical note:* the 15:02 "1.0.0 sealed release / no further maintenance" position was
> superseded by the CSA directive to complete the whole ecosystem. Version metadata stays
> `1.0.0`; no version bump is performed without CSA approval.

---

## Quick Start

```bash
pip install pyside-quasar==1.0.0
```

```python
import sys
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget
from pyside_quasar import Button, Card, Checkbox, theme_manager, ThemeMode

app = QApplication(sys.argv)
theme_manager.set_mode(ThemeMode.DARK)

root = QWidget()
layout = QVBoxLayout(root)
layout.addWidget(Button("Open"))
layout.addWidget(Checkbox("Enable advanced", checked=True))
layout.addWidget(Card())
root.show()
sys.exit(app.exec())
```

Full guide: [docs/quickstart.md](docs/quickstart.md) · [docs/theming.md](docs/theming.md)

---

## Components (full ecosystem)

| Layer | Real Qt carriers |
|---|---|
| **L0 core** | `theme_manager` `ThemeManager` `Color` `Token` `EventBus` `Store` `Router` `Translator` `Validator` `QuasarPainted` `PaintSpec` |
| **L1 primitives** | `Button` `Input` `Checkbox` `Switch` `Radio` `Chip` `Slider` `Range` `Spinner`+`SpinnerType` (23 variants) `Rating` `Knob` `Banner` `Breadcrumbs` `Icon` `Separator` `Space` `Skeleton` `ColorPicker` `DatePicker` `TimePicker` `FileInput` `Editor` `Uploader` `Video` `Image` `Form` `BtnDropdown` `BtnGroup` `BtnToggle` `Fab` `FabAction` |
| **L2 containers** | `Card` `Tabs` `Dialog` `Bar` `Toolbar` `Header` `Footer` `Page` `PageContainer` `Drawer` `ExpansionItem` `Splitter` `Menu` `PopupProxy` `PopupEdit` `List` `Item` `ScrollArea` `Layout` `Stepper` `Timeline` `Carousel` `TabPanels` |
| **L3 data** | `Table` (+`TableModel` / `TableDelegate`) `MarkupTable` `Tree` `Select` `Pagination` `VirtualScroll` `InfiniteScroll` |
| **L4 feedback** | `Toast` `Tooltip` `Notification`+`NotificationRegistry` `AjaxBar` `InnerLoading` `BottomSheet` |
| **L5 directives** | 13 real `QObject` event-filter carriers (`RippleDirective`, `TouchSwipeDirective`, …) |
| **L6 services** | 13 real `QObject` services (`ScreenService`, `PlatformService`, `NotifyService`, `LocalStorageService`, …) |
| **Shells** | `MainLayout` `AuthLayout` `BlankLayout` `QuasarLayout` · `LoginPage` `DashboardPage` `SettingsPage` `QuasarPage` |

Programmatic check:

```python
import pyside_quasar as pq
assert all(pq.get_available_components().values())   # 185 public names, 100% resolvable
```

### Scope (honest boundary)

The ledger is **not** a 1:1 claim of 156 fully-replicated Quasar APIs:

- `widget` (67) / `alias` (20) / `family` (30) / `directive` (13) / `service` (16) = **146
  in-scope** entries, each backed by a real, instantiable Qt class or QObject service.
- `out_of_scope` (10) = Web/Vue/browser-only semantics (`QNoSsr`, `QFormChildMixin`,
  `QIntersection`, `QResizeObserver`, `QScrollObserver`, `QResponsive`, `AddressbarColor`,
  `AppWakeLock`, `Meta`, `SessionStorage`). They are registered explicitly, never counted as
  covered and never faked with empty stubs.
- 23 `QSpinner*` variants are one parameterised `Spinner` + `SpinnerType` enum, not 23 shells.
- Widget specs are declarative semantic carriers; interaction depth is graded (`custom` =
  full interaction). **No padding of the coverage number.**

See [docs/CATALOG.md](docs/CATALOG.md) for the script-generated, signature-sealed ledger.

---

## Theming

Single source of truth: `theme_manager` + `Color`. No hardcoded colors in components.

```python
from pyside_quasar import theme_manager, ThemeMode

theme_manager.set_mode(ThemeMode.LIGHT)
theme_manager.toggle()
print(theme_manager.get_color("primary"))
theme_manager.themeChanged.connect(lambda mode: print("theme ->", mode))
```

> On Windows the gallery also keeps the **native title bar** in sync with the theme
> through DWM (`utils/window_utils.py`); `QPalette` cannot reach OS-drawn non-client areas.

---

## Sealed emblem

The flagship sealed emblem lives in [`resources/icons/`](resources/icons/):

| Artifact | Role |
|---|---|
| `pyside-quasar-sealed.svg` | **Only hand-authored source** — alloy plate, gold seal rim, geometric `Q`, six layer nodes (L1–L6), dashed ledger orbit; the ribbon engraves `v1.0.0` |
| `pyside-quasar-sealed_{16..512}.png` | 8 generated raster sizes |
| `pyside-quasar-sealed.ico` | Generated multi-size ICO (16→256) for the Windows title bar / taskbar |
| `manifest.json` | Generated sha256 ledger for the source and every artifact |

```bash
python scripts/gen_sealed_icon.py          # regenerate from the SVG
python scripts/gen_sealed_icon.py --check  # idempotence gate (hash-only, cross-platform)
```

> The version imprint is part of the artwork: **bumping the package version requires editing
> the SVG and re-running the generator**. Generated artifacts must never be hand-edited.
> `--check` compares hashes only (never re-renders pixels), so Linux and Windows CI agree.

---

## Component gallery

```bash
python gallery/gallery.py                 # open the window
python gallery/gallery.py --smoke        # headless build + grab, CI-ready
python gallery/gallery.py --shot out.png # export a screenshot and exit
```

The gallery is **catalog-driven**: it reads `parity/quasar_catalog.json` at runtime instead of
hand-listing the 156 upstream entries. 9 pages (overview / L1–L4 / L5 directives / L6 services /
shells & templates / out-of-scope), 138 cards, 99 real `QWidget` instances plus 13 QObject
service registrations. It uses the sealed emblem as both the window and application icon
(with an explicit Windows AppUserModelID), and on Windows the **native title bar follows the
theme** — `DARK` → immersive dark, `LIGHT` → light, re-applied on every toggle through the
existing `utils/window_utils.py` DWM wrapper. The shell itself stays Zero-QSS
(`QPalette` + semantic tokens only).

---

## Project entry

[`PROMPT.md`](PROMPT.md) is the self-contained cross-session hand-off prompt with a complete
state snapshot: law-source chain, 156-entry ledger, API surface, eight quality gates,
working-tree / release boundaries, environment pitfalls and the resume protocol. **Read it first
when resuming work on this repository** — the on-disk copy is the single source of truth.

---

## Quality gates

```bash
python scripts/gen_catalog.py --check      # ledger idempotence (156 entries)
python scripts/gen_sealed_icon.py --check  # sealed emblem idempotence
python scripts/check_catalog.py            # 11 catalog law-source checks
python scripts/check_constitution.py       # 8 architecture constitution gates
pytest -q                                 # headless tests (QT_QPA_PLATFORM=offscreen)
python gallery/gallery.py --smoke         # gallery smoke (156 entries / 9 pages)
ruff check src/ tests/ scripts/ gallery/   # static
import-linter lint                        # layer contracts
mkdocs build --strict                     # docs
```

CI runs all of them on every push. See [docs/architecture.md](docs/architecture.md).

---

## Relationship to pyside-nova

Both are "Inspired by Quasar" sister projects with different stacks: pyside-quasar uses
QtWidgets + QPainter; **pyside-nova** uses QtQuick / QML. They share the design inspiration
and the ratified Quasar 2.35.5 upstream ledger, not the code or API. No fork / port /
derived-from claim.

---

## License

MIT. Commercial use allowed. See [LICENSE](LICENSE).

<p align="center"><sub>If this project helps you, you can <a href="https://ifdian.net/a/eagleye168600">buy me a coffee</a> ☕ — entirely optional, no strings attached.</sub></p>
