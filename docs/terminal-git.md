# 终端与 Git 基础操作

本机使用 Windows。以下 Bash 命令在 Git Bash 中验证，语法也适用于 Linux 的 Bash。

```bash
pwd                            # 打印当前路径
ls                             # 查看当前目录
cd opencv-uv                   # 进入 uv 练习目录
cat pyproject.toml             # 读取项目依赖声明
find . -maxdepth 1 -name '*.py' # 找出当前目录的 Python 文件
cd ..                          # 返回仓库根目录
git status --short             # 查看文件变更
git log --oneline              # 查看提交历史
```

从 GitHub 获取仓库用 `git clone <仓库地址>`。本地修改后，用 `git diff` 检查改动，`git add <文件>` 暂存文件，`git commit -m "说明"` 建立提交，`git push origin main` 将提交推送到远端。更新已有工作副本可以用 `git pull --ff-only`。

本练习先提交两套环境的代码和 `Hello OpenCV!` 输出，再将两个脚本的文字改为 `Hello Robotics!` 并重新生成图片、提交。
