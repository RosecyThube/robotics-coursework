# 机器人高项 · 第一阶段练习

本仓库记录 OpenCV 双环境练习、电脑小测验、终端与 Git 操作，以及 Isaac Lab 安装验证。

| 内容 | 文件 |
| --- | --- |
| Conda 环境 + pip 安装 OpenCV | [配置](opencv-conda/environment.yml) · [代码](opencv-conda/main.py) · [图片](opencv-conda/output.png) |
| uv 环境 + 锁定依赖 | [配置](opencv-uv/pyproject.toml) · [代码](opencv-uv/main.py) · [图片](opencv-uv/output.png) |
| 电脑小测验 | [硬件、操作系统与 CUDA](docs/computer.md) |
| 终端与 Git | [操作说明](docs/terminal-git.md) |
| Isaac Lab | [安装与验证回顾](docs/isaac-lab.md) |

## 复现 OpenCV 练习

在仓库根目录打开 PowerShell。Conda 练习使用独立环境运行 Python，再用该解释器的 pip 安装应用依赖。

```powershell
Set-Location opencv-conda
conda env create --prefix .\.conda --file environment.yml
conda run --prefix .\.conda python -m pip install -r requirements.txt
conda run --prefix .\.conda python main.py
Set-Location ..
```

uv 从 `pyproject.toml` 读取依赖声明，按 `uv.lock` 创建和同步独立环境。

```powershell
Set-Location opencv-uv
uv sync --locked
uv run --locked python main.py
Set-Location ..
```

两个脚本各自在所在目录生成一张 300 × 300 的绿色 PNG 图片，叠加白色文字。查看提交记录可对比两次的代码和图片。
