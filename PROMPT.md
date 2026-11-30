# pyside-quasar · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/pyside-quasar/PROMPT.md`（本库根目录）。
> 性质：**本库唯一跨会话入口 + 完整状态快照**。磁盘版即唯一事实源；新会话开场先读本文件，
> 读完按 §A.3 逐条播报，**播报前不得动手改代码 / 不得触碰发布边界**。
> 身份：你是资深 PySide6 / QtWidgets 架构师，我是项目合作开发伙伴（称呼「伙伴」/ **CSA**），
> 助手代号「小诺」。目标：Quasar 全生态 QtWidgets 化，企业级旗舰版封版，不将就、不急功近利。
> 自包含：本文件已内联全部必要上下文，**不依赖云记忆、账号配置或工作区根账本即可接续本库**；
> 跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时一律以**磁盘最新版**为准。
>
> **最后更新：2026-11-29 20:45（T32 四项目 PROMPT.md 拆分入账；现行快照仍为 20:04 v1.0.0 正式发布 / PyPI 上线，实质状态未变）**。
> 按 CSA 19:45 指令，本文件**只保留唯一现行快照，不留旧史料段**；状态锚点一律以
> §A.3 / §0 / §4 为准。历史交付事实另见 `HANDOFF.md` / `SEALED_REPORT.md` /
> `docs/REPORT_FULL_ECOSYSTEM_2026-11-28.md` / 工作区当日日志（那些文件不回改）。
> **2026-11-29 20:45 四项目索引**：工作区根 `../PROMPT.md` 已瘦身为总管入口（只留四项目索引 + 全局机制）。现四项目自包含入口 = `../nova-book/PROMPT.md`（第三条主线）· `../nova-forge/PROMPT.md`（0.6.0 + P10）· `../pyside-nova/PROMPT.md`（生成物，源 `docs/SESSION_HANDOFF.md`）· 本文件。本库 HEAD `8e208f5`（11-29 20:10 只读核对，工作树干净）；跨库冲突时以磁盘最新版为准。

---

## A. 新会话开场区（最高优先级）

### A.1 接续暗语与三段式

| 角色 | 标准话术 |
|---|---|
| 伙伴（唤醒） | **「小诺，小诺，接续」** |
| 小诺（应答） | ①「伙伴，小诺已到位。」+ 报本文件「最后更新」时间 → ② **按 §A.3 逐条播报现行快照**（不得省略、不得只说「无待办」）→ ③「以下是新的待办事项，请指示。」 |

**铁律**：双呼「小诺，小诺」为唯一触发词；播报后**不得自行开工**，不重复调研、不重跑已验证项、
不碰 commit / push / tag / PyPI / 站点。伙伴中途纠正事实 → **当场更新现行段**（本文件不叠旧史料；
已发布史料文件不回改）。

### A.2 事实源优先级

磁盘文件 > 本文件快照 > 粘贴的旧快照 > 云端记忆。发现账实不符**必校准**；
「史料不圆场、账实不符必校准、退场不留残影、法源链不留悬空」。
六处账本（跨库）一律**仅追加现行段、旧段标史料**，禁止回改已发布物 / 已签封的历史段；
**本文件自身为例外**：按 CSA 19:45 指令只留唯一现行快照，不叠加旧史料段。

### A.3 现行快照（逐条播报清单 · 2026-11-28 20:04）

1. **版本与口径**：`1.0.0`（`pyproject.toml` + `__version__` 双源一致），**不升版**；
   现行口径 = **Quasar 全生态对标**（企业级旗舰版封版）。`v1.0.0` 已 tag 并发布至 PyPI。
   升版 / 发布全归 CSA。
2. **法源链**：唯一上游清单 = `../pyside-nova/upstream/manifest-2.35.5.json`（Quasar **2.35.5**
   官方 `dist/api` **156 条**：123 组件 / 13 指令 / 20 插件，sig `694ec4f514deac83`）；
   唯一手写规则 = `parity/catalog_rules.json`（`status: ratified`）；
   `scripts/gen_catalog.py` 脚本计数派生 `parity/quasar_catalog.json` + `docs/CATALOG.md`
   （signature `598b1ee07709324663abbdab…`、生成物禁手改、`--check` 幂等）。
3. **真实数字**：上游 **156** / 适用域 **146** / 面外 **10** / 悬空 **0**；
   disposition `out_of_scope 10 · service 16 · directive 13 · widget 67 · alias 20 · family 30`；
   分层 `L1 72 · L2 36 · L3 7 · L4 2 · L5 13 · L6 16`。面外 10 条为 Web/Vue 专属语义，
   **不算覆盖、不造空壳**；23 个 `QSpinner*` 归纳为一个参数化 `Spinner` + `SpinnerType`；
   **不虚高宣称 156 条 1:1 复刻**。
4. **API 面**：顶层 `__all__` **185 个公开名**（内省 190 = 185 + 5 个 `__xxx__` 元信息名），
   `get_available_components()` 100% True；catalog 引用的 **112 个不同 qt_class** 全部可解析。
   顶层 185 名含 L0 基建、L1~L4 组件族、13 指令、13 服务、layouts / templates。
5. **质量门禁（现行全绿）**：`gen_catalog.py --check` PASS · `check_catalog.py` **11/11** ·
   `check_constitution.py` **8/8** · `pytest -q` **154 passed** · `ruff check` 全净 ·
   `import-linter lint` **3 kept / 0 broken** · `mkdocs build --strict` **EXIT=0** ·
   `python -m build --no-isolation`（base python）sdist **103,863 B** + wheel **133,751 B**
   （20:03 产物，已上传 PyPI，sha256 与线上一致）·
   `gallery/gallery.py --smoke` **PASS**（156 条 / 9 分组 / 138 卡 / OK 99 / FAIL 0 / QObject 13）·
   `gen_sealed_icon.py --check` **PASS 幂等**。CI 每次 push 跑全部 9 个步骤。
   提交后在新 HEAD 树上复跑：`gen_catalog.py --check` PASS（sig `598b1ee077093246`）、
   `gallery/gallery.py --smoke` PASS（156 / 9 / 138 / OK 99 / FAIL 0 / QObject 13）。
6. **封版徽标**：`resources/icons/` 下唯一手写源 `pyside-quasar-sealed.svg`
   （源签名 `24dfd4a87927bfa6`、缎带刻 `v1.0.0`）→ `scripts/gen_sealed_icon.py` 派生
   8 张 PNG（16~512）+ 多尺寸 ICO（16~256）+ `manifest.json`；生成物禁手改，升版必改 SVG 重跑。
7. **画廊观感**：`gallery/gallery.py` 用徽标作窗口 / 应用图标（预置 Windows AppUserModelID），
   Windows 原生标题栏随主题联动（DARK → 沉浸暗色、LIGHT → 浅色，复用
   `utils/window_utils.py` 的 DWM 封装）；外壳 Zero QSS（仅 `QPalette` + 语义 token）。
8. **工作树 / 发布边界**：pyside-quasar 工作树 **0 项**、暂存区 **0 项**、未跟踪 **0 项**；
   HEAD `1df0447`（`chore(release): v1.0.0`）、tag `v1.0.0` → `1df0447`、
   `origin/main` 已同步（push 完成）。**PyPI `pyside-quasar 1.0.0` 已上线为 LATEST RELEASE**
   （whl 133,751 B / sdist 103,863 B，2026-11-28 20:03:44 / 20:03:46 +0800 上传），
   本地 `dist/` 产物 sha256 与 PyPI `digests.sha256` 逐一一致。
   **发布由 CSA 完成**；文档站点无证据、不登记为已完成。详见 §4 / §10。
9. **待办池 0 项**（本库全生态补齐为一次性交付，不入 T 编号）；下一个 **T32** 仍属 pyside-nova 主线。

---

## §0 现行状态（唯一）

- **20:04（现行）**：CSA 完成 **v1.0.0 全链发布**。20:03:09 提交
  `1df0447 chore(release): v1.0.0`（仅 `PROMPT.md`，96 insertions / 84 deletions，
  即 19:45 校准后的唯一现行快照入库）→ 打 tag `v1.0.0` → push `origin/main` →
  20:03 构建 sdist/wheel → 20:03:44 / 20:03:46 +0800 上传 PyPI `pyside-quasar 1.0.0`
  （LATEST RELEASE）。PyPI JSON `info.version = 1.0.0`，`requires_python >=3.10`，
  历史版本 0.2.0 / 0.2.1 / 0.2.2；whl **133,751 B**
  （sha256 `e89908d19cb4bb3a04601516497e55cea4f0c1f822da542a978c0e1aba1e78ae`）、
  sdist **103,863 B**（sha256 `5a454395abfb7080dec4c4bda36185f6cfaff4ae0b9fde922ebab1a826f16fe6`）；
  本地 `dist/` 同两文件 `sha256sum` 与 PyPI `digests.sha256` **逐一相等**（硬证据）。
  现行 HEAD `1df0447`、tag `v1.0.0` → `1df0447`、`origin/main` 同步、
  工作树 / 暂存区 / 未跟踪全部 0。
- **提交链**：`53f9975 (v0.2.2)` → `f3bde0f`（19:45 全生态落地，494 files changed）→
  `1df0447 (v1.0.0)`。**发布动作全由 CSA 完成（不臆断操作者细节）**；小诺本轮零发布动作，
  仅核实与校准账本。
- **构建面回归干净**：wheel **89 文件 / 133,751 B**（无 `resources_rc.py`）、
  sdist **120 文件 / 103,863 B**（114 个 `src/` + setup.cfg / pyproject.toml /
  README.md / PKG-INFO / LICENSE）。早前登记的 qrc 编译产物膨胀（wheel 634,983 B）
  已随封版清理消失，现行体积即为上值。
- **站点**：无证据表明文档站点已上线，**不臆断、不登记为已完成**。
- 本文件按 CSA 19:45 指令**不留旧史料段**；历史交付事实见 `HANDOFF.md` /
  `SEALED_REPORT.md` / `docs/REPORT_FULL_ECOSYSTEM_2026-11-28.md` / 工作区当日日志，
  那些文件按六处账本铁律仅追加、不回改。**20:04 校准留工作树、未提交；
  已发布 sdist / wheel / PyPI 页面零回改**。

## §1 法源链（唯一，不复制版本号、不手写清单）

```
../pyside-nova/upstream/manifest-2.35.5.json   （唯一上游清单，156 条）
        + parity/catalog_rules.json             （唯一手写规则，ratified）
        ↓ scripts/gen_catalog.py                （脚本计数 + sha256 封印逐条 disposition）
parity/quasar_catalog.json  +  docs/CATALOG.md （生成物，禁手改，--check 幂等）
        ↓ scripts/check_catalog.py             （11 项法源链机检）
        ↓ scripts/gen_sealed_icon.py           （图标独立支链：SVG → PNG/ICO/manifest）
```

版本烙印：`pinned = 2.35.5`、`observed = 2.36.0`（**只登记、不投影**；升 pin 为 CSA 独立议题）。
关系声明统一用 **Inspired by**，禁 fork / port / derived-from 表述（机检含否定式文案白名单，不误伤）。

## §2 冻结数字与诚实边界

- 156 条逐条判定：`widget 67 / alias 20 / family 30 / directive 13 / service 16 / out_of_scope 10`。
- 面外 10 条：`QNoSsr` `QFormChildMixin` `QIntersection` `QResizeObserver` `QScrollObserver`
  `QResponsive` `AddressbarColor` `AppWakeLock` `Meta` `SessionStorage`。
- 23 个 `QSpinner*` → 参数化 `Spinner` + `SpinnerType`；widget 规格为声明式语义载体，
  交互深度按 `custom` 分级。**GAP / 覆盖率一律诚实，不放宽口径凑数**。
- 5 个 0~14B 死空壳（`collapse.py` / `drawer.py` / `grid.py` / `chip.py` / `slider.py`）
  已删除（零引用、语义由新模块承载）；宪法门有「零空壳文件」AST 检查防复发。

## §3 质量门禁与可复跑命令

```bash
python scripts/gen_catalog.py --check      # 台账生成器幂等（156 条）
python scripts/gen_sealed_icon.py --check  # 封版徽标生成器幂等（只比哈希、跨平台）
python scripts/check_catalog.py            # 11 项法源链机检
python scripts/check_constitution.py       # 8 道架构宪法门
pytest -q                                 # 154 passed（offscreen）
python gallery/gallery.py --smoke         # 画廊离屏自检
ruff check src/ tests/ scripts/ gallery/   # 静态检查（含生成器与画廊）
import-linter lint                        # 3 kept / 0 broken
mkdocs build --strict                     # EXIT=0（-d 用临时目录，避免污染）
python -m build --no-isolation            # sdist 103,863 B / wheel 133,751 B，须用 base python
```

CI（`.github/workflows/ci.yml`）：matrix `windows-latest / ubuntu-latest` × `3.10 / 3.12`，
job 级 `PYTHONPATH=src`、`QT_QPA_PLATFORM=offscreen`；步骤依次为
gen_catalog --check → gen_sealed_icon --check → check_catalog → 宪法门 → pytest →
gallery --smoke → ruff → import-linter（共 9 步）。

## §4 工作树 / 发布边界（唯一现行）

- **工作树 0 项 / 暂存区 0 项 / 未跟踪 0 项**（`git status --short`），仓库干净。
- **HEAD `1df0447`** — `chore(release): v1.0.0`（2026-11-28 20:03:09 +0800），
  该提交仅含 `PROMPT.md`（96 insertions / 84 deletions）；父提交 `f3bde0f`
  （494 files changed / 8,932+ / 70,913−），HEAD 文件数 190。
- **tags**：`v1.0.0` → `1df0447`、`v0.2.2` → `53f9975`（历史 tag，不回改）。
- **remote** `origin git@github.com:eagleye-china/PySide-Quasar.git`；
  `origin/main` = `1df0447`，与本地 main 同步（push 已完成）。
- **PyPI `pyside-quasar 1.0.0`（LATEST RELEASE）**：

  | 文件 | 大小 | sha256 | 上传时间(+0800) |
  |---|---|---|---|
  | `pyside_quasar-1.0.0-py3-none-any.whl` | 133,751 B | `e89908d19cb4bb3a04601516497e55cea4f0c1f822da542a978c0e1aba1e78ae` | 20:03:44 |
  | `pyside_quasar-1.0.0.tar.gz` | 103,863 B | `5a454395abfb7080dec4c4bda36185f6cfaff4ae0b9fde922ebab1a826f16fe6` | 20:03:46 |

  本地 `dist/` 同两文件 `sha256sum` 与 PyPI `digests.sha256` **逐一相等**（硬证据）。
- **构建面**：wheel 89 文件、无 `resources_rc.py`；sdist 120 文件，不含 `docs/`、
  `parity/`、`resources/icons/`、`PROMPT.md`。`pyproject.toml` 版本 `1.0.0`；
  不升版 / 不重签 / 不升 pin。
- ⚠️ **已发布物观察项（不回改、交 CSA）**：PyPI 长描述来自 README.md，其中
  `<img src="resources/icons/...svg">` 与 `docs/CATALOG.md` / `PROMPT.md` /
  `README_zh.md` 等相对链接在 PyPI 页面不解析（这些文件未随 sdist 发布）。
  已发布版本零回改；若需修，由 CSA 决定新版本 + 绝对 URL。
- **发布动作已由 CSA 完成**（commit / push / tag / PyPI）；小诺不代发布。
  文档站点无证据，不登记为已完成。

## §5 关键文件地图

| 路径 | 作用 |
|---|---|
| `PROMPT.md` | 本文件：唯一跨会话入口 + 20:04 现行快照（不留旧史料段） |
| `parity/catalog_rules.json` | 全生态对标唯一手写规则（ratified） |
| `parity/quasar_catalog.json` / `docs/CATALOG.md` | 逐条台账 / 人读视图（生成物） |
| `resources/icons/pyside-quasar-sealed.svg` | 封版徽标唯一手写源（刻 `v1.0.0`） |
| `resources/icons/*.png` / `*.ico` / `manifest.json` | 徽标生成物（禁手改） |
| `scripts/gen_catalog.py` / `check_catalog.py` / `check_constitution.py` / `gen_sealed_icon.py` | 生成器与机检 |
| `gallery/gallery.py` | catalog 驱动组件画廊（9 页 / 138 卡 / `--smoke` / `--shot`） |
| `src/pyside_quasar/core/base/painted.py` | `PaintSpec` + `QuasarPainted` 参数化自绘引擎 |
| `src/pyside_quasar/directives.py` / `services.py` | 13 指令（Qt 事件过滤器）/ 13 QObject 服务 |
| `AI_CONSTITUTION.md` | 宪法（含 §六 全生态法源链） |
| `HANDOFF.md` / `SEALED_REPORT.md` | 封版交接与实证报告（历史交付物，不回改） |
| `docs/REPORT_FULL_ECOSYSTEM_2026-11-28.md` | 全生态实证报告 |
| `CHANGELOG.md` | `[Unreleased]` 为现行口径 |
| `utils/window_utils.py` | 既有 DWM 封装（`enable_dark_title_bar`，属性 20 → 19 回退） |

## §6 铁律

1. 自绘组件 **Zero QSS**（`QPainter` + 语义 token）；唯一白名单为 `theme_manager._apply_global_qss`
   的原生控件主题适配，由宪法门锁定。画廊外壳只用 `QPalette`，不写 `setStyleSheet`。
2. 禁 `QPen.setWidth(int)`，用 `setWidthF(float)`；宪法门按 AST 区分接收者，
   **不误伤** `QRectF.setWidth(qreal)`。硬编码色零命中，颜色走 `theme_manager` / `Color` / token。
3. **生成物禁手改**：`docs/CATALOG.md`、`parity/quasar_catalog.json`、`resources/icons/*`
   （PNG/ICO/manifest）。改规则 / 改 SVG / 改源码 → 必重跑对应生成器并复跑 `--check`。
4. 改 SVG 图案或升包版本 → 必须同步徽标缎带版本号并重跑 `gen_sealed_icon.py`。
5. 六处账本登记链（跨库）：`../PROMPT.md` → `../NOVA_WORKSPACE.md` →
   `../.workbuddy/memory/MEMORY.md` → 当日日志 → 本 `PROMPT.md` → 实证报告；
   **仅追加现行段、旧段标史料**（六处账本口径）。本 `PROMPT.md` 自身按 CSA 19:45 指令
   只留唯一现行段、不叠旧史料。
6. 发布（`commit / push / tag / PyPI / 站点`）一律归 CSA；20:03 已由 CSA 完成
   v1.0.0 全链发布（`1df0447` / `v1.0.0` / `origin/main` / PyPI）。
   小诺只交付工作树 + 验收 + 账本，**不代发布、不回改已发布物**。
7. 库组件优先零手搓（DWM 复用 `utils/window_utils.py` 而非重写 ctypes）。

## §7 环境与坑位（实跑才暴露，逐条有据）

| # | 坑位 | 处理 |
|---|---|---|
| 1 | 渲染含 `<text>` 的 SVG 若无 `QGuiApplication` / `offscreen`，Qt 字体数据库初始化 abort（**RC=127、无 stderr**） | `gen_sealed_icon.py::_render_png` 设 `QT_QPA_PLATFORM=offscreen` + 模块级持有 `QGuiApplication` 强引用 |
| 2 | offscreen 中文 / SVG 文字渲染成方块 | headless 时 `setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")`（仅 Windows 且目录存在） |
| 3 | 图标生成物跨平台不确定（字体差异） | `--check` **只比哈希、不重渲染**；源 SVG sha256 ↔ manifest、各产物 sha256 ↔ manifest，CI 上 Linux/Windows 一致 |
| 4 | Windows 原生标题栏由 DWM 绘制，`QPalette` 管不到；`grabWindow` / offscreen 抓不到非客户区 | 用 `DwmGetWindowAttribute(attr=20)` **回读**验证（实测 DARK→`1` / LIGHT→`0` / DARK→`1`）；屏幕抓图受前台窗口遮挡，不伪造截图 |
| 5 | 任务栏图标按 exe + AppUserModelID 缓存 | 创建窗口前 `SetCurrentProcessExplicitAppUserModelID("pyside-quasar.gallery.1_0_0")`；实测 `WM_GETICON` small/big 句柄非空 |
| 6 | `Badge` 是浮层组合组件，退出时 Qt 析构期回调已回收 Python 包装的 `eventFilter` | 画廊 `cleanup()` / `closeEvent()` 退出前 `detach()`，噪音归零 |
| 7 | `python -m build --no-isolation` 在 `pyside6_nova` 环境缺 `setuptools` → `ModuleNotFoundError` | 改用 base `/c/Users/Administrator/miniconda3/python.exe`（setuptools 75.1.0）；CI 走 `pip install -e .` 不受影响，非代码缺陷 |
| 8 | 全库 pytest SIGSEGV | 那是 **pyside-nova** 的坑位 49，本库 154 passed 正常，不混用口径 |
| 9 | `QVariantList` / 构造契约差异 | 画廊对带参类走显式工厂（`Badge(target, 3)` / `TabItem("home")` / `Router(QStackedWidget)`），失败如实标注、不兜空壳 |
| 10 | ruff 格式化会把 LF 文件写成 CRLF | 本库 CRLF / LF 混用按文件保持；Edit 后复核 `CRLF 数 == LF 数`，避免整文件 diff 噪音 |
| 11 | `git add` 后 index blob 比工作树小（34,955 B → 34,103 B），易误判「内容缺失」 | 差值 = 行数 852 × 1 B，为 CRLF→LF 归一化；比对 `git show :path` 行数与工作树行数即可确认内容零丢失 |
| 12 | PyPI 长描述里的相对路径（`<img src="resources/icons/...">`、`docs/CATALOG.md`、`PROMPT.md`、`README_zh.md`）在 pypi.org 页面不解析 | 这些文件未随 sdist 发布；已发布版本零回改，后续版本改用绝对 URL 或把资源纳入 sdist（交 CSA 决定） |

环境：`/c/Users/Administrator/miniconda3/envs/pyside6_nova/python.exe`（PySide6 **6.12**，
pytest / ruff / mkdocs / import-linter / Pillow 均在此）；构建用 base
`/c/Users/Administrator/miniconda3/python.exe`；`PYTHONPATH=src`、headless `QT_QPA_PLATFORM=offscreen`。

## §8 待办池

**0 项**。本库全生态补齐为一次性交付，不占用工作区 T 编号；下一个 **T32** 属 pyside-nova 主线。
可选后续固化（未做，交 CSA 决定）：徽标深色专用变体、画廊 `--shot` 截图纳入文档站、
文档站点发布（无证据、待 CSA）、PyPI 页面相对链接 / 图片改用绝对 URL（需新版本，
已发布物不回改）、升版时同步徽标版本号。

## §9 接续协议（三段式，逐条不可省）

1. 读**磁盘最新版** `pyside-quasar/PROMPT.md`，报「最后更新」时间（当前 `2026-11-28 20:04`）。
2. 按 **§A.3 逐条播报** 9 项快照（版本口径 / 法源链 / 真实数字 / API 面 / 门禁 /
   徽标 / 画廊观感 / 工作树与发布边界 / 待办池），**中间必须真的列出来**。
3. 交还控制权：「以下是新的待办事项，请指示。」——**不得自行开工、不得发布**。
4. 伙伴给出新指令 → 当场更新 §A.3 / §0 现行段并开工；本文件只保留唯一现行段，
   已发布史料文件不回改。
5. 完成后：全链 §3 复跑 → 实证报告追加现行段 → 当日日志追加 → 更新本文件「最后更新」戳
   → 如实登记发布边界，**未授权不 commit / push / tag / PyPI**。

## §10 🆕 20:04 现行追加（v1.0.0 正式发布 · 唯一现行）

CSA 于 20:04 发来 PyPI 发布页截图（`pyside-quasar 1.0.0` / `LATEST RELEASE` /
`Released: less than 10 seconds ago`）→ 触发账实校准。

- **事实核定（线上 + 本地双源）**：PyPI JSON `info.version = 1.0.0` 为 latest，
  `requires_python >=3.10`，历史版本 0.2.0 / 0.2.1 / 0.2.2；
  1.0.0 两文件上传于 `2026-11-28T12:03:44.637084Z` / `12:03:46.340830Z`
  （= 20:03:44 / 20:03:46 +0800）。本地 `dist/` 两文件 `sha256sum` 与 PyPI
  `digests.sha256` **逐一相等**，确认上传的就是本地 20:03 构建产物。
- **发布链**：`53f9975 (v0.2.2)` → `f3bde0f`（19:45 全生态落地，494 files changed）
  → `1df0447 chore(release): v1.0.0`（20:03:09，仅 `PROMPT.md` 96+/84−，
  即把 19:45 唯一现行快照提交入库）→ tag `v1.0.0` → push `origin/main` → build → PyPI。
  工作树归零、远端同步。**发布动作全由 CSA 完成，不臆断操作者细节**；小诺本轮零发布动作。
- **构建面回归**：wheel 89 文件 / 133,751 B（无 `resources_rc.py`）、
  sdist 120 文件 / 103,863 B；早前记录的 qrc 编译产物膨胀（wheel 634,983 B）
  已随封版清理消失，现行体积以本段为准。
- **已发布物观察项**：sdist 不含 `docs/` / `parity/` / `resources/icons/` / `PROMPT.md`，
  PyPI 长描述的相对图片与文档链接在页面不解析；**已发布 sdist / wheel / PyPI 页面零回改**，
  交 CSA 决定后续版本是否用绝对 URL 修正（坑位 12）。
- **本文件更新**：按「唯一现行快照、别留旧史料」把 19:45 段替换为 20:04 现行，
  校准 §A.3 / §0 / §3 / §4 / §6 / §8 / §9 的 HEAD、tag、push、PyPI、构建体积与发布边界；
  法源链、冻结数字、门禁、铁律、坑位恒定内容保留（坑位新增第 12 条）。
  历史交付事实仍见 `HANDOFF.md` / `SEALED_REPORT.md` / 实证报告 / 当日日志，不回改。
- **边界**：本 20:04 **文档校准**留工作树、未 commit / 未 push（PyPI 1.0.0 已发布且不重发）；
  已发布物零回改；不升版 / 不重签 / 不升 pin。站点无证据、不登记为已完成。
