# pyside-quasar · 跨会话接续提示词（PROMPT.md）

> 位置：`D:/Porjects/PyCharm/PySide6/Nova/pyside-quasar/PROMPT.md`（本库根目录）。
> 性质：**本库唯一跨会话入口 + 完整状态快照**。磁盘版即唯一事实源；新会话开场先读本文件，
> 读完按 §A.3 逐条播报，**播报前不得动手改代码 / 不得触碰发布边界**。
> 身份：你是资深 PySide6 / QtWidgets 架构师，我是项目合作开发伙伴（称呼「伙伴」/ **CSA**），
> 助手代号「小诺」。目标：Quasar 全生态 QtWidgets 化，企业级旗舰版封版，不将就、不急功近利。
> 自包含：本文件已内联全部必要上下文，**不依赖云记忆、账号配置或工作区根账本即可接续本库**；
> 跨库总账另见 `../PROMPT.md` / `../NOVA_WORKSPACE.md`，冲突时一律以**磁盘最新版**为准。
>
> **最后更新：2026-11-28 18:08**（现行段：18:08 观感 / 封版徽标 / 文档 / 接续锚点四合一打磨；
> 下方 🆕 18:08 段覆盖 17:38、16:47、15:02 等旧口径，旧段一律标史料、不回改）。

---

## A. 新会话开场区（最高优先级）

### A.1 接续暗语与三段式

| 角色 | 标准话术 |
|---|---|
| 伙伴（唤醒） | **「小诺，小诺，接续」** |
| 小诺（应答） | ①「伙伴，小诺已到位。」+ 报本文件「最后更新」时间 → ② **按 §A.3 逐条播报现行快照**（不得省略、不得只说「无待办」）→ ③「以下是新的待办事项，请指示。」 |

**铁律**：双呼「小诺，小诺」为唯一触发词；播报后**不得自行开工**，不重复调研、不重跑已验证项、
不碰 commit / push / tag / PyPI / 站点。伙伴中途纠正事实 → **当场追加现行段**（不回改史料）。

### A.2 事实源优先级

磁盘文件 > 本文件快照 > 粘贴的旧快照 > 云端记忆。发现账实不符**必校准**；
「史料不圆场、账实不符必校准、退场不留残影、法源链不留悬空」。
更新账本一律**仅追加现行段、旧段标史料**，禁止回改已发布物 / 已签封的历史段。

### A.3 现行快照（逐条播报清单 · 2026-11-28 18:08）

1. **版本与口径**：`1.0.0`（`pyproject.toml` + `__version__` 双源一致），**不升版**；
   现行口径 = **Quasar 全生态对标**（CSA 新指令覆盖 15:02「一次性封版 / 后续不再维护 /
   空壳不进 API」旧结论，旧文档标史料）。升版 / 发布全归 CSA。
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
   `python -m build --no-isolation`（base python）sdist + wheel 成功 ·
   `gallery/gallery.py --smoke` **PASS**（156 条 / 9 分组 / 138 卡 / OK 99 / FAIL 0 / QObject 13）·
   `gen_sealed_icon.py --check` **PASS 幂等**。CI 每次 push 跑全部 9 个步骤。
6. **封版徽标**：`resources/icons/` 下唯一手写源 `pyside-quasar-sealed.svg`
   （源签名 `24dfd4a87927bfa6`、缎带刻 `v1.0.0`）→ `scripts/gen_sealed_icon.py` 派生
   8 张 PNG（16~512）+ 多尺寸 ICO（16~256）+ `manifest.json`；生成物禁手改，升版必改 SVG 重跑。
7. **画廊观感**：`gallery/gallery.py` 用徽标作窗口 / 应用图标（预置 Windows AppUserModelID），
   Windows 原生标题栏随主题联动（DARK → 沉浸暗色、LIGHT → 浅色，复用
   `utils/window_utils.py` 的 DWM 封装）；外壳 Zero QSS（仅 `QPalette` + 语义 token）。
8. **工作树 / 发布边界**：pyside-quasar 工作树 **482 项**（`git status --short`，含 362 个
   staged delete 等 15:02 既存项）、暂存区 **365 项**；HEAD 仍 `53f9975 chore(release): v0.2.2`。
   **未 commit / push / tag / PyPI / 站点上线**；发布动作全归 CSA。
   ⚠️ `gallery/gallery.py` 为 `AM` / `RM`，**index 里是 49B 空壳、worktree 才是 852 行成品**，
   CI 现依赖成品 —— 提交前**必须** `git add gallery/gallery.py`，否则 CI 的 `--smoke` 会在空壳上失败。
9. **待办池 0 项**（本库全生态补齐为一次性交付，不入 T 编号）；下一个 **T32** 仍属 pyside-nova 主线。

---

## §0 现行状态与史料边界

- **18:08（现行）**：CSA 指令「1. 暗色主题时标题栏也暗色 2. 设计企业级旗舰版封版图标放
  `resources/icons/` 并应用到 `gallery.py` 3. 优化完善 README.md / README_zh.md 等 md 文档
  4. 将本库包含快照的提示词 PROMPT.md 放在 pyside-quasar/ 根目录」→ 四合一打磨完现，
  详见 §10。零 src 改动、零生成物手改、零史料回改、零发布动作。
- **17:38（史料）**：`--smoke` 接入 CI、ruff 检查范围加 `gallery/`、活文档命令块同步、
  `pyproject.toml` 死路径 `examples` → `gallery` 校准。
- **17:30（史料）**：`gallery/gallery.py` 由 51B 空壳完善为 catalog 驱动组件画廊。
- **16:47（史料）**：Quasar 全生态补齐（156 条台账 / 185 公开名 / 8 道宪法门 / 154 passed）。
- **15:02（史料）**：1.0.0「真实资产封版 / 后续不再维护」——**已被 16:47 覆盖**，
  `HANDOFF.md` / `SEALED_REPORT.md` / `CHANGELOG.md [1.0.0]` 旧段原样保留、不回改。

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
python -m build --no-isolation            # 须用 base python，见 §7
```

CI（`.github/workflows/ci.yml`）：matrix `windows-latest / ubuntu-latest` × `3.10 / 3.12`，
job 级 `PYTHONPATH=src`、`QT_QPA_PLATFORM=offscreen`；步骤依次为
gen_catalog --check → gen_sealed_icon --check → check_catalog → 宪法门 → pytest →
gallery --smoke → ruff → import-linter。

## §4 工作树 / 发布边界（如实登记，不臆断）

- 工作树 **482 项**：`84 M` / `28 ??` / `5  D`（未暂存删除）/ `362 D `（暂存删除）/
  `1 AM` / `1 R ` / `1 RM`。暂存区 **365 项**
  （`1 A LICENSE` + `362 D` + `2 R100`）；**文件本身均为历史遗留，staged 状态由
  17:45 前后的外部 `git add -A` 类操作产生，本轮零 `git add`**（不臆断操作者）。
  两个 R100 之一为 `resources/resources_rc.py` →
  `src/pyside_quasar/resources/resources_rc.py`（15:02 重构移动）。
- 计数口径：16:47 账本「121 项」、17:38 账本「134 项」均为当时中间态；
  17:51 复核为 479（staged 由 20 → 365 展开），18:08 为 481（新增图标目录与生成器）。
  差异来自暂存删除展开与外部 git 操作，**非本轮臆造**，旧段不回改。
- ⚠️ **构建面变化（如实登记）**：上述移动后的 `resources_rc.py`（11-03 遗留的
  **1,351,669 B** qrc 编译产物）进入 `src` 包后，本轮 `python -m build` 产物由 17:38 的
  sdist 100,890 B / wheel 132,568 B（88 文件）变为 **sdist 598,427 B /
  wheel 634,983 B（90 文件）**。构建 EXIT=0、**非代码缺陷**；若发布前不希望携带该编译产物，
  须由 CSA 调整 `packages` / package-data 口径。
- HEAD `53f9975 chore(release): v0.2.2`；`pyproject.toml` 版本 `1.0.0`（未提交）。
  **未 commit / push / tag / PyPI / 站点上线**；发布动作全归 CSA。
- ⚠️ **提交陷阱（最高优先）**：`gallery/gallery.py` 在 index 中是 **49B 空壳**、
  worktree 是 **852 行成品**（`AM` / `RM`）。CSA 提交前须
  `git add gallery/gallery.py`（以及新增的 `resources/icons/`、`scripts/gen_sealed_icon.py`、
  本 `PROMPT.md`），否则 CI 的 `--smoke` 步骤会在空壳上失败。

## §5 关键文件地图

| 路径 | 作用 |
|---|---|
| `PROMPT.md` | 本文件：跨会话入口 + 状态快照 |
| `parity/catalog_rules.json` | 全生态对标唯一手写规则（ratified） |
| `parity/quasar_catalog.json` / `docs/CATALOG.md` | 逐条台账 / 人读视图（生成物） |
| `resources/icons/pyside-quasar-sealed.svg` | 封版徽标唯一手写源（刻 `v1.0.0`） |
| `resources/icons/*.png` / `*.ico` / `manifest.json` | 徽标生成物（禁手改） |
| `scripts/gen_catalog.py` / `check_catalog.py` / `check_constitution.py` / `gen_sealed_icon.py` | 生成器与机检 |
| `gallery/gallery.py` | catalog 驱动组件画廊（9 页 / 138 卡 / `--smoke` / `--shot`） |
| `src/pyside_quasar/core/base/painted.py` | `PaintSpec` + `QuasarPainted` 参数化自绘引擎 |
| `src/pyside_quasar/directives.py` / `services.py` | 13 指令（Qt 事件过滤器）/ 13 QObject 服务 |
| `AI_CONSTITUTION.md` | 宪法（含 §六 全生态法源链） |
| `HANDOFF.md` / `SEALED_REPORT.md` | 15:02 封版史料（头部有 🆕 现行校准） |
| `docs/REPORT_FULL_ECOSYSTEM_2026-11-28.md` | 实证报告（§8 / §9 为现行追加） |
| `CHANGELOG.md` | `[Unreleased]` 为现行口径，`[1.0.0]` 段为史料 |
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
   **仅追加现行段、旧段标史料**。
6. 发布（`commit / push / tag / PyPI / 站点`）：除 CSA 明确授权的一次性提交外一律归 CSA，
   小诺只交付工作树 + 验收 + 账本。
7. 库组件优先零手搓（本轮 DWM 复用 `utils/window_utils.py` 而非重写 ctypes）。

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

环境：`/c/Users/Administrator/miniconda3/envs/pyside6_nova/python.exe`（PySide6 **6.12**，
pytest / ruff / mkdocs / import-linter / Pillow 均在此）；构建用 base
`/c/Users/Administrator/miniconda3/python.exe`；`PYTHONPATH=src`、headless `QT_QPA_PLATFORM=offscreen`。

## §8 待办池

**0 项**。本库全生态补齐为一次性交付，不占用工作区 T 编号；下一个 **T32** 属 pyside-nova 主线。
可选后续固化（未做，交 CSA 决定）：把 `gen_sealed_icon.py --check` 已接入 CI（已做）、
为徽标增加深色专用变体、把画廊 `--shot` 截图纳入文档站、升版时同步徽标版本号。

## §9 接续协议（三段式，逐条不可省）

1. 读**磁盘最新版** `pyside-quasar/PROMPT.md`，报「最后更新」时间（当前 `2026-11-28 18:08`）。
2. 按 **§A.3 逐条播报** 9 项快照（版本口径 / 法源链 / 真实数字 / API 面 / 门禁 /
   徽标 / 画廊观感 / 工作树与发布边界 / 待办池），**中间必须真的列出来**。
3. 交还控制权：「以下是新的待办事项，请指示。」——**不得自行开工、不得发布**。
4. 伙伴给出新指令 → 当场在 §A.3 / §0 追加现行段并开工；旧段一条不回改。
5. 完成后：全链 §3 复跑 → 实证报告追加现行段 → 当日日志追加 → 更新本文件「最后更新」戳
   → 如实登记发布边界，**未授权不 commit / push / tag / PyPI**。

## §10 🆕 18:08 现行追加（四合一打磨 · 本段为现行）

CSA 指令：「1. 暗色主题时，标题栏也暗色 2. 给 pyside-quasar 库设计一款企业级旗舰版封版图标
放在 `resources/icons/` 下，并应用到 gallery.py 3. 优化完善更新 README.md、README_zh.md 等
修改 md 文档 4. 看到你的成就，我有信心继续将此库运维下去，请继续好，将本库包含快照的提示词
PROMPT.md 放在 pyside-quasar/ 根目录下」。

- **① 暗色原生标题栏**：`gallery/gallery.py` 复用 `utils/window_utils.py::enable_dark_title_bar`，
  新增 `showEvent` → `_sync_title_bar()` 与 `_on_theme_changed()` 联动；`set_app_user_model_id()`
  在窗口创建前预置 ID。实测 `DwmGetWindowAttribute(20)` 回读 `1 → 0 → 1`，`WM_GETICON`
  small/big 句柄非空；Zero QSS 与非 Windows 安全降级不变。
- **② 封版徽标**：新建 `resources/icons/pyside-quasar-sealed.svg`（合金底板 + 金色封印边框 +
  几何 `Q` + 六个 L1~L6 节点 + 虚线台账轨道 + 缎带 `v1.0.0 · SEALED`）；
  新建 `scripts/gen_sealed_icon.py`（QtSvg 渲染 8 张 PNG + 手写 ICO 容器 7 尺寸 +
  sha256 manifest、零第三方依赖、`--check` 幂等）；gallery 用 ICO 作窗口 / 应用图标。
- **③ 文档**：双语 README 增徽标、Sealed emblem / 组件画廊 / 项目入口三章与图标生成器门禁；
  `docs/index.md` / `quickstart.md` / `theming.md` 同步现行口径；`CHANGELOG.md`、实证报告 §9、
  当日日志追加现行段；`.github/workflows/ci.yml` 加「封版徽标生成器幂等」步骤（共 9 步）。
  史料段（`HANDOFF.md` / `SEALED_REPORT.md` / 16:47 报告验收表）零回改。
- **④ 接续锚点**：本 `PROMPT.md` 落 `pyside-quasar/` 根目录，自包含 §A / §0~§10 全量快照，
  支撑 CSA 后续独立运维与新会话接续。
- **边界**：零 `src/pyside_quasar` 改动、零生成物手改、零史料回改、不升版 / 不重签 /
  不升 pin；工作树 482 项、暂存区 365 项均 15:02 既存 + 本轮新增，**未执行任何
  `git add` / commit / push / tag / PyPI / 站点上线**，发布归 CSA。
