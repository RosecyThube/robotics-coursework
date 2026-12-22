# Isaac Lab 安装与验证

- 安装目录为 `F:\IsaacLab`，源码位于 `src`。
- 检出分支 `release/3.0.0`，验证时的提交为 `0e073af`。
- 使用 Python 3.12.16 和 uv 0.14.0，通过 `uv sync --locked` 安装默认 Newton 环境。首次安装跳过 Isaac Sim 套件。

## 实际遇到的问题

| 现象 | 处理和结果 |
| --- | --- |
| 原驱动 561.00 低于该分支 CUDA 13 环境的要求，NVIDIA 安装程序返回错误 | 核对显卡硬件 ID 和驱动包签名后，通过 Windows PnPUtil 安装匹配的显示驱动。用 `nvidia-smi` 确认更新到 621.47。 |
| Windows 长路径支持关闭 | 按该分支安装文档启用 Windows 长路径。 |
| `uv pip check` 报告 NumPy 与 Numba 不兼容，Open3D 缺少 ipywidgets | 在虚拟环境内把 NumPy 调整为 2.4.6，并补装 ipywidgets。再次检查通过。 |
| CPU MuJoCo 试跑在接触初始化环节返回 `NotImplementedError` | GPU 验证使用该分支的 Newton MJWarp 后端。 |

## GPU 验证

```powershell
& 'F:\IsaacLab\isaaclab.cmd' train --rl_library rsl_rl --task Isaac-Cartpole-Direct --device cuda:0 --num_envs 16 --max_iterations 1 physics=newton_mjwarp
```

倒立摆仿真运行在 `cuda:0`。16 个并行环境在一轮 PPO 中共采集 256 步，训练正常退出并保存 `model_0.pt`。一次迭代用于验证安装和训练链路。本机详细日志位于 `F:\IsaacLab\logs`。

参考 [release/3.0.0 官方安装说明](https://github.com/isaac-sim/IsaacLab/blob/release/3.0.0/docs/source/isaaclab/installation.rst)。
