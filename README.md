# Chest X-ray AI Lab

一个适合研0/研一持续深入的生物医学 AI 入门项目：从胸部 X 光图像分类开始，逐步升级到多标签分类、可解释性、检测/分割和小型 Demo 系统。

## 项目目标

这个项目不是一次性课程作业，而是一个可以持续 6-24 个月逐步完善的长期作品集。你可以一边做项目，一边学习 Python、PyTorch、医学图像处理、机器学习评估、论文阅读、GitHub 项目管理和模型部署。

最终希望形成一个完整能力闭环：

- 能读取和整理公开医学图像数据集。
- 能训练基础分类模型，并规范评估结果。
- 能用 Grad-CAM 等方法解释模型关注区域。
- 能扩展到肺炎检测、气胸分割等更难任务。
- 能写清楚 README、实验记录和项目报告。
- 能做出一个可演示的小系统，服务简历、导师汇报和毕业方向探索。

## 推荐学习路径

1. 跑通环境：Python、Git、虚拟环境、依赖安装。
2. 跑通最小数据集：优先使用 MedMNIST 的 ChestMNIST。
3. 完成二分类或多标签分类 baseline。
4. 加入训练曲线、混淆矩阵、AUC 等评估指标。
5. 使用 ResNet/DenseNet 做迁移学习。
6. 加入 Grad-CAM 可解释性热力图。
7. 扩展到 RSNA 肺炎检测或 SIIM-ACR 气胸分割。
8. 用 Streamlit 或 FastAPI 做一个上传图片预测 Demo。

## 当前仓库结构

```text
THE_work1/
  README.md
  PROJECT_PLAN.md
  LEARNING_TASKS.md
  requirements.txt
  pyproject.toml
  .gitignore
  docs/
    00_start_here.md
    01_environment.md
    02_dataset_guide.md
    03_git_github_guide.md
    04_learning_flow.md
    05_environment_check_report.md
    06_study_roadmap.md
  experiments/
    experiment_log_template.md
  scripts/
    check_environment.py
  src/
    chestxray_ai/
      __init__.py
  .vscode/
    settings.json
    extensions.json
    tasks.json
```

## 第一天要做什么

先不要急着训练大模型。第一天只完成三件事：

1. 看完 [docs/00_start_here.md](docs/00_start_here.md)。
2. 按 [docs/01_environment.md](docs/01_environment.md) 建好 Python 环境。
3. 运行环境检查脚本：

```powershell
python scripts/check_environment.py
```

如果这三步完成，你就已经真正开始了。入门最难的地方不是模型，而是从“想做”变成“每天能推进一点”。

## 项目原则

- 先完整，再高级。
- 先复现，再创新。
- 先小数据跑通，再换大数据。
- 每次实验都要记录，不要只留一个最终结果。
- README 要持续更新，因为它就是未来给导师、面试官和自己看的作品说明书。
