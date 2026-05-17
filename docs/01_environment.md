# 环境搭建

## 1. 进入项目目录

```powershell
cd E:\Codex_selfthink\THE_work1
```

## 2. 创建虚拟环境

```powershell
python -m venv .venv
```

## 3. 激活虚拟环境

```powershell
.\.venv\Scripts\Activate.ps1
```

如果 PowerShell 提示脚本执行策略问题，可以先查询并按提示调整。不要随便复制不理解的系统命令。

## 4. 安装依赖

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

如果安装 PyTorch 很慢或失败，先不要慌。PyTorch 可能需要根据电脑 CUDA/CPU 环境选择安装命令。第一阶段可以先用 CPU 版本。

## 5. 检查环境

```powershell
python scripts/check_environment.py
```

看到 Python、Numpy、Torch 等版本输出，就说明第一步成功。

## 6. Git 第一次提交

```powershell
git status
git add .
git commit -m "Initial project scaffold"
```

以后每完成一个小功能，都提交一次。不要等“大功告成”再提交。

