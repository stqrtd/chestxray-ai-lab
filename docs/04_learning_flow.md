# Learning Flow

## Current status

You already have the right project shell, Git repo, and VS Code setup direction.
The main blocker is not motivation. It is that your Python environment is not ready
for actual deep learning work yet, so the learning path feels blurry.

We solve this in one order only:

1. Repair the Python environment.
2. Learn only the minimum needed for the next project step.
3. Turn each learning step into a small visible project result.
4. Keep one experiment log every week.

## Phase 0: Repair the environment first

Goal: make sure VS Code can run Python, install packages, and execute project scripts.

Do this first:

1. Install Python 3.11 if you do not already have it.
2. Open the project in VS Code.
3. Create a new environment named `.venv311` instead of reusing the broken `.venv`.
4. Select `.venv311\\Scripts\\python.exe` as the VS Code interpreter.
5. Install requirements.
6. Run `scripts/check_environment.py`.

Success standard:

- VS Code shows the selected interpreter path correctly.
- `python --version` inside the VS Code terminal matches the environment.
- `python scripts/check_environment.py` runs without missing-package errors.

## Phase 1: Learn Python only for this project

Goal: do not study Python broadly. Learn only the parts needed for medical image work.

What to learn:

- variables, lists, dictionaries, functions
- `for` loops and `if`
- file paths
- `numpy`
- `pandas`
- `matplotlib`

What to build:

- a tiny script that loads data
- a tiny script that shows a few images
- a tiny script that saves one figure

How long:

- about 5 to 7 days of focused practice

Success standard:

- you can explain what each script does
- you can run it yourself without copying random code blindly

## Phase 2: Learn the machine learning workflow

Goal: understand the training pipeline before worrying about model complexity.

What to learn:

- train / validation / test split
- labels and classes
- overfitting
- loss
- accuracy
- confusion matrix

What to build:

- a notebook or script that reads the dataset
- prints dataset size
- shows label distribution
- visualizes several samples

Suggested dataset:

- ChestMNIST first

Success standard:

- you can explain why we do not evaluate only on the training set
- you can explain why medical tasks often need more than accuracy

## Phase 3: Learn PyTorch by building a baseline

Goal: build your first real model, even if it is simple.

What to learn:

- tensor
- dataset
- dataloader
- model
- optimizer
- training loop
- save / load model

What to build:

- a baseline CNN classification model
- training loss curve
- validation accuracy
- saved weights in a local folder excluded from Git

Success standard:

- the model trains end to end
- you understand the rough role of each file
- you record one experiment using the template

## Phase 4: Learn evaluation and interpretation

Goal: move from "the code runs" to "the result means something".

What to learn:

- precision, recall, F1
- ROC-AUC
- sensitivity and specificity
- error analysis
- Grad-CAM

What to build:

- confusion matrix image
- ROC curve
- 3 to 5 Grad-CAM visualizations
- a short section in README about model mistakes

Success standard:

- you can answer: where did the model look, and what kind of mistakes did it make

## Phase 5: Learn a more research-like extension

Goal: choose one extension that makes the project feel deeper.

Option A:

- multi-label classification

Option B:

- pneumonia detection

Option C:

- pneumothorax segmentation with U-Net

Recommendation:

- choose multi-label classification first
- then segmentation if your advisor direction becomes more image-processing heavy

## Phase 6: Turn the project into a portfolio

Goal: make it useful for advisor meetings, internships, and future job search.

What to build:

- a clean README
- experiment records
- result screenshots
- a small demo with Streamlit

What to write:

- what problem the project solves
- which dataset you used
- which model you trained
- what metrics you got
- what the limitations are

## Daily study method

Use this rule:

- 30 percent learn
- 50 percent implement
- 20 percent summarize

A good 2-hour session:

1. 20 minutes reading or watching one focused topic
2. 70 minutes coding one small step
3. 30 minutes writing notes and updating the experiment log

## Weekly rhythm

Monday to Friday:

- one small coding step per day

Saturday:

- fix bugs and organize code

Sunday:

- write a weekly summary
- plan next week's one core goal

## Best learning path for you

You are not starting from zero-zero. You already have engineering exposure, which is useful.
So your best path is not "finish all theory first". Your best path is:

- learn just enough theory
- immediately attach it to one project task
- keep the task size small
- repeat

That is how we turn confusion into momentum.

## Suggested learning resources

Python:

- official Python tutorial
- Bilibili beginner Python playlists with hands-on scripts

PyTorch:

- official PyTorch tutorials
- "60-minute Blitz" style beginner material

Machine learning basics:

- Andrew Ng style introductory ML content
- any beginner-friendly Chinese explanation of train/valid/test and metrics

Medical imaging:

- MONAI tutorials
- beginner articles on classification vs detection vs segmentation

Keep one rule:

- when you study a resource, connect it to today's project step immediately

Do not binge ten hours of passive learning without coding.

## What you should do next

Today:

1. read `docs/05_environment_check_report.md`
2. create a new `.venv311`
3. select it in VS Code
4. run the environment check

After that:

1. create the first dataset exploration script
2. show a few ChestMNIST images
3. write the first experiment log

