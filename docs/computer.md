# 电脑小测验

| 项目 | 检查结果 |
| --- | --- |
| 电脑型号 | ASUS ROG Zephyrus G16（GA605WV） |
| CPU | AMD Ryzen AI 9 HX 370 |
| 独立显卡 | NVIDIA GeForce RTX 4060 Laptop GPU，约 8 GB 显存 |
| 操作系统 | Windows 11 家庭版 26H2，64 位，内部版本 26300 |
| NVIDIA 驱动 | 621.47 |

## 为什么这个环境需要 NVIDIA 显卡？

当前 Isaac Lab 环境里的 PyTorch 安装的是 CUDA 13 构建（`2.11.0+cu130`），Newton 的 GPU 仿真也使用 NVIDIA Warp。选择 `cuda:0` 时，这条运行路径需要能运行 CUDA 内核的 NVIDIA GPU，以及支持相应 CUDA 运行时的驱动。其他厂商的显卡要依赖软件提供并支持其他计算后端。

在 Windows 中可用 `Get-CimInstance Win32_ComputerSystem`、`Get-CimInstance Win32_Processor` 和 `Get-CimInstance Win32_OperatingSystem` 检查系统信息。用 `nvidia-smi` 检查 NVIDIA GPU 和驱动。

参考 [Isaac Lab 安装文档](https://github.com/isaac-sim/IsaacLab/blob/release/3.0.0/docs/source/isaaclab/installation.rst)。
