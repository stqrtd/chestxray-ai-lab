# Git 和 GitHub 使用指南

## 本地 Git 基础

查看状态：

```powershell
git status
```

添加修改：

```powershell
git add .
```

提交修改：

```powershell
git commit -m "Describe what changed"
```

查看历史：

```powershell
git log --oneline
```

## 上传到 GitHub 的常见方式

由于当前电脑没有安装 GitHub CLI，可以使用下面这种方式：

1. 打开 GitHub。
2. 新建一个仓库，例如 `chestxray-ai-lab`。
3. 不要勾选自动创建 README，因为本地已经有 README。
4. 复制仓库 HTTPS 地址。
5. 在本地项目目录运行：

```powershell
git remote add origin https://github.com/你的用户名/chestxray-ai-lab.git
git branch -M main
git push -u origin main
```

如果你之后安装并登录了 GitHub CLI，也可以用 `gh repo create` 自动创建仓库。

## 提交习惯建议

建议每次提交只做一类事情：

- `docs: add project plan`
- `data: add dataset loading note`
- `train: add baseline cnn`
- `eval: add auc and confusion matrix`
- `demo: add streamlit app`

提交信息不用花哨，清楚就好。

