# PyPI 发布操作指南

> 适用范围：`pyside-quasar` 项目的打包、测试发布、正式发布全流程。
> 环境假定：Windows + PowerShell（或 CMD），项目根目录为 `pyside-quasar/`。
> 相关规范：PEP 440（版本号）、PEP 621（`pyproject.toml` 元数据）、Semantic Versioning。

---

## 一、项目信息速查

| 项 | 值 |
| --- | --- |
| 包名 | `pyside-quasar`（import 名为 `pyside_quasar`） |
| 当前版本 | 见 `pyproject.toml` 的 `version` 字段 |
| Python 要求 | `>=3.10` |
| 测试仓库 | https://test.pypi.org/project/pyside-quasar/ |
| 正式仓库 | https://pypi.org/project/pyside-quasar/ |
| 官方分类器列表 | https://pypi.org/classifiers/ |
| GitHub 仓库 | https://github.com/eagleye-china/PySide-Quasar |

---

## 二、一次性准备工作

### 1. 安装构建工具

```powershell
pip install --upgrade build twine
```

如需校验分类器合法性（强烈建议）：

```powershell
pip install trove-classifiers
```

### 2. 账号与 2FA

- 正式 PyPI：https://pypi.org/
- 测试 TestPyPI：https://test.pypi.org/

两个站点是**完全独立的两套账号体系**，需分别注册、分别开启 2FA。

开启 2FA 时会在网页上给出密钥（或二维码），可用任意 TOTP 工具生成 6 位验证码：

- 网页工具：https://2faco.com/ （粘贴密钥即可出码，无需安装 App）
- 绑定成功后**必须保存 PyPI 提供的恢复码（recovery codes）**，App 或设备丢失时只能靠它登录

> 注意：TOTP 强依赖系统时间，Windows 需开启「自动设置时间」，否则验证码永远校验失败。

### 3. 创建 API Token（上传用）

开启 2FA 后，`twine` 必须用 API Token 上传，不能再用账号密码。

1. 登录 PyPI → Account settings → API tokens → Add token
2. Scope 选择：`Entire account (all projects)`；首次发布时项目尚不存在，无法选项目级 scope
3. 生成的 token 以 `pypi-` 开头，**只显示一次**，立即保存
4. TestPyPI 需单独再建一个 token

### 4. 配置 `.pypirc`

项目根目录已存在 `.pypirc`。推荐使用环境变量方式，避免 token 明文入库：

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = ${PYPI_TOKEN}

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = ${TESTPYPI_TOKEN}
```

也可直接用明文 token，但**务必确认 `.pypirc` 已被 `.gitignore` 忽略**，绝不能推送到 GitHub。

上传时用户名固定为 `__token__`，密码为 token 本身。

---

## 三、版本号规范

| 场景 | 版本格式 | 示例 |
| --- | --- | --- |
| 预发布 / 测试 | `x.y.z` + `bN` | `0.2.0b1`、`0.2.0b2` |
| 正式稳定版 | `x.y.z` | `0.2.0` |
| 补丁（仅修 Bug，不改 API） | `x.y.z+1` | `0.2.1` |
| 新功能（向下兼容） | `x.y+1.0` | `0.3.0` |
| 破坏性变更 | `x+1.0.0` | `1.0.0` |

规则要点：

- 预发布版排序低于同号正式版（`0.2.0b1 < 0.2.0`），`pip install` 默认不安装预发布版
- **版本号一经成功上传，永久锁定，不可覆盖、不可复用**，即使删除 release 也只是隐藏页面
- TestPyPI 与正式 PyPI 的版本号空间互不影响，同一版本号可在两边各上传一次

---

## 四、标准发版流程

### 步骤 1：改版本号

编辑 `pyproject.toml`：

```toml
[project]
name = "pyside-quasar"
version = "0.2.2"
```

### 步骤 2：更新 CHANGELOG

在 `CHANGELOG.md` 最上方新增本次条目，分类使用：`✨ Features` / `🐛 Fixes` / `📦 Build & CI` / `📝 Docs`。

### 步骤 3：提交并打标签

```powershell
git add .
git commit -m "chore: release 0.2.2"
git tag -a v0.2.2 -m "release v0.2.2"
git push origin master --tags
```

### 步骤 4：跑 TestPyPI

```powershell
.\build_test.bat
```

或手动执行四步：

```powershell
if (Test-Path "dist") { Remove-Item -Recurse -Force dist }
python -m build
python -m twine check dist/*
python -m twine upload --repository testpypi dist/*
```

### 步骤 5：干净环境验证

**新建**一个隔离环境（不要复用已有开发环境）验证安装：

```powershell
conda create -n verify_pypi python=3.11 -y
conda activate verify_pypi
pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ pyside-quasar==0.2.2
python -c "import pyside_quasar; print(pyside_quasar.__version__)"
```

说明：

- TestPyPI 只托管本项目自身，依赖（如 `PySide6`）需从正式 PyPI 拉取，因此要加 `--extra-index-url`
- 同时验证：README 在 PyPI 页面渲染正常、`dist/` 里同时有 `.whl` 和 `.tar.gz`

### 步骤 6：正式发布

```powershell
.\build_prod.bat
```

或手动：

```powershell
if (Test-Path "dist") { Remove-Item -Recurse -Force dist }
python -m build
python -m twine check dist/*
python -m twine upload --repository pypi dist/*
```

### 步骤 7：发布后核对

```powershell
pip install --upgrade pyside-quasar
```

确认：https://pypi.org/project/pyside-quasar/ 页面版本号、描述、分类器、文件列表均正确。

---

## 五、现有脚本说明

| 脚本 | 用途 | 上传目标 |
| --- | --- | --- |
| `build_test.bat` | 清理 → 构建 → 校验 → 上传 | TestPyPI |
| `build_prod.bat` | 清理 → 构建 → 校验 → 上传 | 正式 PyPI |

两个脚本都会清理 `dist/`、`build/`、`src/*.egg-info`，并在任一步失败时 `pause` 停下来，避免带着错误继续上传。

脚本删不掉 `dist` 的常见原因与处理：

- 资源管理器正打开 `dist` 窗口 → 关闭
- PyCharm 正在预览 `.whl` 文件 → 关闭预览
- 上一轮 `twine` 进程未退出 → 关掉终端重开
- 仍被占用则重启终端后再执行

---

## 六、常见报错速查

| 报错信息 | 原因 | 处理 |
| --- | --- | --- |
| `400 ... is not a valid classifier` | `classifiers` 里有官方白名单之外的自造分类 | 删除非法项，见第八节校验方法 |
| `400 File already exists` | 该版本号已上传过 | 升级版本号后重传，不能覆盖 |
| `403 Invalid or non-existent authentication information` | token 错误 / `.pypirc` 配置错 / 用户名没填 `__token__` | 核对 username 与 token |
| `403 ... Two-factor authentication` | 账号已开 2FA 但仍用密码上传 | 改用 API Token |
| `twine check` 报 `InvalidDistribution` | README 格式或元数据字段有问题 | 检查 `readme`、`license`、字段类型 |
| `python -m build` 报 `ModuleNotFoundError: build` | 未安装构建工具 | `pip install build` |
| `error: package directory 'src/xxx' does not exist` | `pyproject.toml` 中包路径与实际目录不一致 | 核对 `[tool.setuptools.packages.find]` |
| `git push` 报 `non-fast-forward` | 本地与远程历史分叉 | `git pull origin master --rebase` 后再推 |

### 本次真实踩坑记录（分类器）

`twine check` 通过并不代表 `classifiers` 合法——它只查语法，**PyPI 后端才做白名单校验**，于是出现「check 全绿、上传 400」：

```
'Framework :: PySide6' is not a valid classifier.
```

`Framework :: Qt`、`Framework :: PySide6` 都不在官方列表中，Qt 相关的**唯一合法分类器**是：

```toml
"Environment :: X11 Applications :: Qt"
```

同时注意以下两项是过时写法，新版应替换为标准操作系统分类：

| 过时写法 | 推荐写法 |
| --- | --- |
| `Environment :: MacOS X` | `Operating System :: MacOS :: MacOS X` |
| `Environment :: Win32 (MS Windows)` | `Operating System :: Microsoft :: Windows` |

---

## 七、当前 `pyproject.toml` 推荐分类器配置

```toml
classifiers = [
    "Development Status :: 3 - Alpha",
    "Environment :: X11 Applications :: Qt",
    "Intended Audience :: Developers",
    "Operating System :: OS Independent",
    "Operating System :: Microsoft :: Windows",
    "Operating System :: MacOS :: MacOS X",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Software Development :: User Interfaces",
    "Topic :: Desktop Environment",
    "Typing :: Typed",
]
```

想强调 PySide6 / Quasar 特性，请写进 `description` 或 README，**不要写进 `classifiers`**。

---

## 八、分类器合法性校验（上传前必做）

```python
from trove_classifiers import classifiers

my_list = [
    "Development Status :: 3 - Alpha",
    "Environment :: X11 Applications :: Qt",
    "Intended Audience :: Developers",
    "Operating System :: OS Independent",
    "Operating System :: Microsoft :: Windows",
    "Operating System :: MacOS :: MacOS X",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Software Development :: User Interfaces",
    "Topic :: Desktop Environment",
    "Typing :: Typed",
]

invalid = [c for c in my_list if c not in classifiers]
print("❌ 非法：", invalid) if invalid else print("✅ 全部合法")
```

把结果为空作为发版前的硬性门禁，可有效避免一次失败上传。

---

## 九、发布前检查清单

- [ ] `pyproject.toml` 版本号已递增，且未与历史版本重复
- [ ] `CHANGELOG.md` 已补充本次条目
- [ ] `classifiers` 已通过 `trove-classifiers` 校验
- [ ] `python -m build` 成功，`dist/` 中同时生成 `.whl` 与 `.tar.gz`
- [ ] `twine check dist/*` 全部 PASS
- [ ] TestPyPI 上已用干净环境安装、导入、跑通最小示例
- [ ] README 在 PyPI 页面渲染正常，内部链接与图片可访问
- [ ] `.pypirc` 未被 Git 跟踪，token 未出现在任何提交中
- [ ] Git 已 commit 并打 tag 推送
- [ ] 正式发布后核对 PyPI 页面与 `pip install` 结果

---

## 十、禁忌清单

1. 不要跳过 TestPyPI 直接发正式包（正式包不可覆盖）
2. 不要尝试用同一版本号重复上传，任何删除操作都无法释放版本号
3. 不要把 API Token 写进代码、README、CI 日志或提交历史
4. 不要在多分支协作仓库上使用 `git push --force`
5. 不要在 `classifiers` 中填写官方列表以外的自定义分类
6. 不要用 `twine check` 通过来推断元数据一定合法
7. 不要丢失 2FA 恢复码
