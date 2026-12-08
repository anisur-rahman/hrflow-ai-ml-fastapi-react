# Project Setup Commands

A record of every command used to set up this project, in order, with an explanation of **why** each one was run. Use it to understand the setup or to recreate it on another machine.

**Contents:** [← Back to README](../README.md)

1. [Install Python](#1-install-python)
2. [Create the uv project](#2-create-the-uv-project)
3. [Pin the Python version](#3-pin-the-python-version)
4. [Create the virtual environment](#4-create-the-virtual-environment)
5. [Activate the virtual environment](#5-activate-the-virtual-environment)
6. [Check which Python is being used](#6-check-which-python-is-being-used)
7. [Create the monorepo folder structure](#7-create-the-monorepo-folder-structure)
8. [Make the Python folders importable packages](#8-make-the-python-folders-importable-packages)
9. [Keep empty folders in Git](#9-keep-empty-folders-in-git)
10. [Install the core data science and ML libraries](#10-install-the-core-data-science-and-ml-libraries)
11. [Install development tools](#11-install-development-tools)
12. [Sync the environment](#12-sync-the-environment)
13. [Commit and publish to GitHub](#13-commit-and-publish-to-github)
14. [Configure VS Code](#14-configure-vs-code)
15. [Write and run the first Python program](#15-write-and-run-the-first-python-program)
16. [Add a Ruff lint workflow (GitHub Actions)](#16-add-a-ruff-lint-workflow-github-actions)
17. [Set up JupyterLab](#17-set-up-jupyterlab)
18. [Update .gitignore](#18-update-gitignore)
19. [Run the first quality checks](#19-run-the-first-quality-checks)
- [Quick start on a new machine](#quick-start-on-a-new-machine)

---

## 1. Install Python

```zsh
uv python install 3.12
```

**What:** Downloads and installs Python 3.12 (3.12.12 at the time) using `uv`.
**Why:** `uv` manages Python versions itself, so the project doesn't depend on whatever Python happens to be on the system (macOS Python, Homebrew, or Conda). Python 3.12 is chosen because it is mature and well supported by the ML libraries this project uses (PyTorch, Hugging Face, MLflow, etc.).

---

## 2. Create the uv project

```zsh
uv init --python 3.12
```

**What:** Turns the current folder into a uv project. It created:

| File | Purpose |
|---|---|
| `pyproject.toml` | Project name, version, Python requirement and dependency list |
| `.python-version` | Tells uv which Python version this folder uses |
| `main.py` | A starter script |
| `README.md` | Project documentation |
| `.gitignore` | Files Git should ignore (e.g. `.venv`, `__pycache__`) |
| `.git/` | A new Git repository |

**Why:** `pyproject.toml` is the modern, standard way to describe a Python project and its dependencies, replacing `requirements.txt` + `setup.py`.

---

## 3. Pin the Python version

```zsh
uv python pin 3.12
```

**What:** Writes `3.12` into `.python-version`.
**Why:** Guarantees everyone (and every CI machine) uses the same Python version for this project. `uv init --python 3.12` had already done this, so this step just confirmed it.

---

## 4. Create the virtual environment

```zsh
uv venv
```

**What:** Creates a `.venv/` folder containing an isolated Python 3.12 environment.
**Why:** Keeps this project's packages separate from other projects and from the system/Conda Python, so versions never conflict. `.venv` is listed in `.gitignore` and is never committed — anyone can recreate it with `uv sync`.

---

## 5. Activate the virtual environment

```zsh
source .venv/bin/activate
```

**What:** Puts `.venv/bin` at the front of your `PATH` in the current terminal, so `python` and `pip` point to the project's environment. The prompt shows `(hrflow-ai-ml-fastapi-react)` when active. Run `deactivate` to leave.
**Why:** Lets you type plain `python ...`, `pytest`, `jupyter lab`, etc.

> **Tip:** Activation is optional with uv. `uv run <command>` (e.g. `uv run python main.py`, `uv run pytest`) always uses `.venv` automatically, even without activating.

---

## 6. Check which Python is being used

```zsh
python --version
which python
```

**What:** Shows the Python version and the path of the `python` executable currently on your `PATH`.
**Why:** To verify the venv is active. Expected when active:

```text
Python 3.12.12
/Users/<you>/codebase/hrflow-ai-ml-fastapi-react/.venv/bin/python
```

If it shows `/opt/miniconda3/bin/python` (Python 3.13), the venv is **not** active — Conda's `(base)` environment is being used instead. Run `source .venv/bin/activate` from the project folder. If the prompt changes but the path doesn't, run `rehash` (zsh caches command locations).

### Optional: stop Conda auto-activating

```zsh
conda config --set auto_activate_base false
```

**Why:** Conda activates its `(base)` environment in every new terminal, which can hide the project's Python. This turns that off (takes effect in new terminals). Conda still works with `conda activate` when needed.

---

## 7. Create the monorepo folder structure

```zsh
mkdir -p frontend

mkdir -p backend/app/api/v1
mkdir -p backend/app/core
mkdir -p backend/app/schemas
mkdir -p backend/app/services
mkdir -p backend/app/inference
mkdir -p backend/tests

mkdir -p machine_learning/training
mkdir -p machine_learning/preprocessing
mkdir -p machine_learning/evaluation
mkdir -p machine_learning/pipelines

mkdir -p deep_learning/sentiment
mkdir -p deep_learning/resume
mkdir -p deep_learning/recommendation

mkdir -p data/raw
mkdir -p data/processed
mkdir -p data/synthetic

mkdir -p models
mkdir -p notebooks
mkdir -p scripts

mkdir -p mlops/mlflow
mkdir -p mlops/monitoring
mkdir -p mlops/prometheus
mkdir -p mlops/grafana

mkdir -p infrastructure/terraform

mkdir -p .github/workflows

mkdir -p docs
```

**What:** Creates every folder of the project. `-p` creates parent folders as needed and doesn't error if a folder already exists.
**Why:** The project is a **monorepo** — frontend, backend, ML code, MLOps and infrastructure all live in one repository, which keeps versions in sync and makes the whole system easy to navigate. See the *Project Structure* section of the [README](../README.md#8-project-structure) for what each folder is for.

---

## 8. Make the Python folders importable packages

```zsh
find backend machine_learning deep_learning \
  -type d -exec touch {}/__init__.py \;
```

**What:** Finds every folder (`-type d`) under `backend`, `machine_learning` and `deep_learning` and creates an empty `__init__.py` in each (`touch` creates an empty file).
**Why:** An `__init__.py` marks a folder as a Python **package**, so code can be imported with dotted paths like `from backend.app.services import ...` and tools such as Pytest find modules reliably.

---

## 9. Keep empty folders in Git

```zsh
find frontend data models notebooks scripts mlops \
  infrastructure docs .github \
  -type d -empty -exec touch {}/.gitkeep \;
```

**What:** Finds every **empty** folder (`-empty`) in the non-Python parts of the project and creates an empty `.gitkeep` file in it.
**Why:** Git tracks files, not folders, so empty folders would disappear from the repository. `.gitkeep` is just a naming convention for a placeholder file; it can be deleted once the folder has real files.

---

## 10. Install the core data science and ML libraries

```zsh
uv add numpy pandas
uv add matplotlib seaborn
uv add scikit-learn joblib
```

**What:** Installs the packages into `.venv`, adds them to `dependencies` in `pyproject.toml`, and records exact versions in `uv.lock`.

| Package | Why it's needed |
|---|---|
| `numpy` | Fast numerical arrays — the foundation of almost all Python ML |
| `pandas` | Tabular data (DataFrames): loading, cleaning and transforming CSV data |
| `matplotlib` | Core plotting library for charts and figures |
| `seaborn` | Statistical visualizations built on matplotlib, great for EDA |
| `scikit-learn` | Classical ML: regression, classification, clustering, preprocessing, metrics |
| `joblib` | Saving and loading trained models to/from disk (`.joblib` files) |

**Why `uv add` instead of `pip install`:** `uv add` installs **and** records the dependency in `pyproject.toml` and `uv.lock`, so the environment can be reproduced exactly. It is also much faster than pip.

PyTorch, Hugging Face, MLflow and DVC are deliberately **not** installed yet — they are added when the roadmap reaches those topics, keeping the environment small until they're needed.

---

## 11. Install development tools

```zsh
uv add --dev jupyterlab ipykernel pytest ruff
```

**What:** Installs tools into a separate `dev` dependency group in `pyproject.toml`.

| Package | Why it's needed |
|---|---|
| `jupyterlab` | Notebook environment for exploration and experiments (`uv run jupyter lab`) |
| `ipykernel` | Lets Jupyter (and VS Code notebooks) run code using this project's `.venv` |
| `pytest` | Test runner for unit and integration tests (`uv run pytest`) |
| `ruff` | Very fast linter and formatter (`uv run ruff check .`, `uv run ruff format .`) |

**Why `--dev`:** These are needed for development only, not to run the application in production. Keeping them separate means production Docker images stay smaller (`uv sync --no-dev`).

---

## 12. Sync the environment

```zsh
uv sync
```

**What:** Makes `.venv` exactly match `uv.lock` — installs anything missing and removes anything not listed.
**Why:** Run this after cloning the repo, after pulling changes that modified `pyproject.toml`/`uv.lock`, or whenever the environment seems out of date. Right after `uv add` it reports nothing to do, because `uv add` already synced.

---

## 13. Commit and publish to GitHub

```zsh
git add -A
git commit -m "Initial project setup: uv Python 3.12 environment, monorepo structure, core ML dependencies, README"
```

**What:** Stages every new/changed file (`-A`) and saves a snapshot (commit) in the local Git history.
**Why:** Commits record the project's history so changes can be reviewed and undone. `.venv/` is excluded by `.gitignore`; `.DS_Store` (macOS) and `.ipynb_checkpoints/` (Jupyter autosaves) were also added to `.gitignore`.

```zsh
gh repo create anisur-rahman/hrflow-ai-ml-fastapi-react --public \
  --description "An end-to-end AI/ML workforce analytics platform ..." \
  --source . --remote origin --push
```

**What:** Uses the GitHub CLI to create the public repository on GitHub, set its description, add it as the `origin` remote, and push the local `main` branch — all in one step.
**Why:** Faster and less error-prone than creating the repo on the website and then running `git remote add` + `git push` manually.

For later changes:

```zsh
git add <files>
git commit -m "Describe the change"
git push
```

`main` tracks `origin/main`, so a plain `git push` is enough.

### Add repository topics

```zsh
gh repo edit anisur-rahman/hrflow-ai-ml-fastapi-react \
  --add-topic artificial-intelligence --add-topic machine-learning \
  --add-topic deep-learning --add-topic mlops --add-topic ai-engineering \
  --add-topic python --add-topic fastapi --add-topic react \
  --add-topic typescript --add-topic scikit-learn --add-topic pytorch \
  --add-topic huggingface --add-topic mlflow --add-topic dvc \
  --add-topic docker --add-topic terraform --add-topic aws \
  --add-topic github-actions --add-topic explainable-ai \
  --add-topic workforce-analytics
```

**What:** Adds topic tags, shown in the repository's *About* panel on GitHub.
**Why:** Topics make the repository discoverable in GitHub search and topic pages, which helps recruiters and other developers find it. GitHub allows at most 20 topics, so this list is full. Topics are a repository setting, not a file, so nothing needs committing.

---

## 14. Configure VS Code

### Check which extensions are already installed

```zsh
code --list-extensions --show-versions
```

**What:** Lists every installed VS Code extension with its version.
**Why:** Check before installing, so you don't reinstall what's already there. (The `code` command comes from VS Code: Cmd+Shift+P → *Shell Command: Install 'code' command in PATH*.)

### Install the extensions

```zsh
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension ms-toolsai.jupyter
code --install-extension charliermarsh.ruff
code --install-extension ms-azuretools.vscode-docker
code --install-extension eamodio.gitlens
code --install-extension dbaeumer.vscode-eslint
code --install-extension esbenp.prettier-vscode
```

| Extension | Why it's needed |
|---|---|
| `ms-python.python` | Core Python support: run, debug, and select the project interpreter |
| `ms-python.vscode-pylance` | Fast autocomplete, type checking, and go-to-definition for Python |
| `ms-toolsai.jupyter` | Run Jupyter notebooks (`notebooks/`) directly inside VS Code |
| `charliermarsh.ruff` | Shows Ruff lint errors as you type and formats Python on save |
| `ms-azuretools.vscode-docker` | Manage Dockerfiles, images, and containers (Month 3) |
| `eamodio.gitlens` | See who changed each line and when, and browse Git history in the editor |
| `dbaeumer.vscode-eslint` | Lint the React/TypeScript frontend |
| `esbenp.prettier-vscode` | Format frontend code (TypeScript, CSS, JSON, Markdown) consistently |

Installing an extension that's already installed does nothing. To update one to the latest version, add `--force`.

### Select the project's Python interpreter

1. Press **Cmd+Shift+P**.
2. Search for **Python: Select Interpreter**.
3. Select the interpreter inside `.venv` (`.venv/bin/python`, Python 3.12.12).
4. Open a new VS Code terminal.
5. Run `which python` to verify. It should print the project's `.venv/bin/python` path.

**Why:** Otherwise VS Code may use Conda's Python 3.13, which doesn't have the project's packages, so imports show as errors and notebooks run in the wrong environment. Choosing `.venv` also means new VS Code terminals activate it automatically.

### Create workspace settings

```zsh
mkdir -p .vscode
```

Then create `.vscode/settings.json`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.terminal.activateEnvironment": true,
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  },
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true
  }
}
```

| Setting | Why |
|---|---|
| `python.defaultInterpreterPath` | Uses the project's `.venv` Python by default, so you don't have to select it by hand on each machine |
| `python.terminal.activateEnvironment` | Activates `.venv` automatically in every new VS Code terminal |
| `editor.formatOnSave` | Formats files every time you save, so the code style stays consistent |
| `[python]` → `editor.defaultFormatter` | Uses Ruff to format Python files |
| `files.exclude` | Hides Python's `__pycache__` and Pytest's `.pytest_cache` folders from the file explorer |

**Why a workspace file:** Settings in `.vscode/settings.json` apply only to this project and are committed to Git, so anyone who opens the repository in VS Code gets the same setup.

#### Why is this needed if the interpreter was already selected?

It isn't strictly required: selecting the interpreter (above) is enough to make VS Code use the right Python on one machine. The settings file adds three things that selecting the interpreter can't:

1. **It saves the choice in the project.** *Python: Select Interpreter* stores the choice in VS Code's own hidden storage on your machine, not in the project. It's lost if you clone the repository somewhere else, use another computer, or someone else opens the project. `python.defaultInterpreterPath` puts the choice in a committed file, so it's automatic everywhere.
2. **It sets up formatting.** Installing the Ruff extension doesn't make it format your code. `editor.formatOnSave` formats each file when you save it, and `"[python]": { "editor.defaultFormatter": "charliermarsh.ruff" }` makes Ruff the Python formatter (otherwise VS Code may ask which formatter to use, or use a different one). This matters later because Ruff will also run in GitHub Actions: if the editor formats with the same tool, code passes that check before it's pushed.
3. **It hides clutter.** `files.exclude` hides the `__pycache__` and `.pytest_cache` folders that Python and Pytest create everywhere. They are only hidden in VS Code's file explorer and still exist on disk; `.gitignore` is what keeps them out of Git.

Two of the settings don't do much on their own: `python.terminal.activateEnvironment: true` is already VS Code's default, and the Python extension usually detects a `.venv` folder in the project by itself. They're included to make the setup explicit rather than depending on defaults.

**In short:** selecting the interpreter is a one-time click that only applies on your machine. The settings file is the shared version for every machine, and it also turns on format-on-save with Ruff.

---

## 15. Write and run the first Python program

### Replace `main.py`

`uv init` generated a "Hello" placeholder in `main.py`. It was replaced with a small workforce analytics program that uses five fictional employees (no database needed):

```python
import numpy as np
import pandas as pd


def main():
    employees = {
        "employee": [
            "Employee A",
            "Employee B",
            "Employee C",
            "Employee D",
            "Employee E",
        ],
        "department": ["IT", "HR", "IT", "Finance", "IT"],
        "experience": [2, 5, 8, 10, 12],
        "salary": [60000, 75000, 95000, 110000, 130000],
    }

    df = pd.DataFrame(employees)

    print("=" * 50)
    print("HRFlow AI - Workforce Analytics Platform")
    print("=" * 50)

    print("\nEmployee Dataset:")
    print(df)

    print("\nTotal Employees:", len(df))

    print("Average Salary:", np.mean(df["salary"]))

    print("Highest Salary:", df["salary"].max())

    print("Average Experience:", df["experience"].mean())

    print("\nAverage Salary by Department:")
    print(df.groupby("department")["salary"].mean())


if __name__ == "__main__":
    main()
```

**What each part does:**

| Code | Purpose |
|---|---|
| `import numpy as np` / `import pandas as pd` | Load the two libraries under their standard short names |
| `employees = {...}` | The data: a dictionary where each key is a column name and each value is that column's list of values |
| `pd.DataFrame(employees)` | Turns the dictionary into a DataFrame, a table with rows and named columns |
| `len(df)` | Number of rows (employees) |
| `np.mean(df["salary"])` | Average salary, using NumPy |
| `df["salary"].max()` | Highest salary, using a pandas method |
| `df["experience"].mean()` | Average years of experience |
| `df.groupby("department")["salary"].mean()` | Splits the rows by department and averages salary within each one |
| `if __name__ == "__main__":` | Runs `main()` only when the file is run directly, not when another file imports it |

**Why:** A first check that the environment works end to end: Python 3.12, the `.venv`, NumPy and pandas. It also introduces the DataFrame, which most of the project's ML code will be built on.

### Run it

```zsh
uv run python main.py
```

**What:** Runs `main.py` with the project's `.venv` Python. `uv run` doesn't need the environment to be activated.

**Output:**

```text
==================================================
HRFlow AI - Workforce Analytics Platform
==================================================

Employee Dataset:
     employee department  experience  salary
0  Employee A         IT           2   60000
1  Employee B         HR           5   75000
2  Employee C         IT           8   95000
3  Employee D    Finance          10  110000
4  Employee E         IT          12  130000

Total Employees: 5
Average Salary: 94000.0
Highest Salary: 130000
Average Experience: 7.4

Average Salary by Department:
department
Finance    110000.0
HR          75000.0
IT          95000.0
Name: salary, dtype: float64
```

The numbers `0`–`4` on the left are the DataFrame's **index** (row labels), which pandas adds automatically. IT's average is (60,000 + 95,000 + 130,000) ÷ 3 = 95,000.

The last result has two extra lines that are normal:

- **`department`** above the results is the name of the column the data was grouped by.
- **`Name: salary, dtype: float64`** is the summary pandas prints under a single column of results (a *Series*). It says the column is `salary` and the values are decimal numbers.

To hide both, print `df.groupby("department")["salary"].mean().to_string(header=False)` instead.

---

## 16. Add a Ruff lint workflow (GitHub Actions)

### Check the current Actions setup

```zsh
gh workflow list --all
gh run list --limit 5
gh api repos/anisur-rahman/hrflow-ai-ml-fastapi-react/actions/permissions
```

**What:** Lists the repository's workflows, its recent workflow runs, and whether Actions is enabled.
**Why:** While a repository has no workflows, GitHub's **Actions** tab redirects to a "Choose a workflow" template page (`/actions/new`). These commands confirmed that Actions was enabled and simply had no workflows yet. The page goes away once a workflow file is pushed.

### Run Ruff locally first

```zsh
uv run ruff check .
```

**What:** Lints every Python file in the project.
**Why:** Confirms the code passes before the same check runs on GitHub, so the first run doesn't fail on existing code.

### Create the workflow

Create `.github/workflows/lint.yml`:

```yaml
name: Lint

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  ruff:
    name: Ruff
    runs-on: ubuntu-latest

    steps:
      - name: Check out code
        uses: actions/checkout@v7

      - name: Install uv
        uses: astral-sh/setup-uv@v10.4.2
        with:
          enable-cache: true

      - name: Run Ruff
        run: uv run --locked ruff check .
```

| Part | Why |
|---|---|
| `on: push` to `main`, `pull_request` | Runs the check on every push to `main` and on every pull request |
| `permissions: contents: read` | Gives the workflow only read access to the repository (least privilege) |
| `actions/checkout@v7` | Downloads the repository's code onto the GitHub runner |
| `astral-sh/setup-uv@v10.4.2` | Installs uv; `enable-cache` reuses downloaded packages between runs to make them faster |
| `uv run --locked ruff check .` | Runs the Ruff version locked in `uv.lock`, the same one used locally. `--locked` fails the run if `uv.lock` is out of date with `pyproject.toml` |

The `.github/workflows/.gitkeep` placeholder was deleted, since the folder now has a real file.

> **Note:** `astral-sh/setup-uv` only publishes exact version tags (like `v10.4.2`), not short major tags like `v10`. The first push used `@v10` and failed with *"Unable to resolve action `astral-sh/setup-uv@v10`"*. `actions/checkout` does publish `v7`.

**Why only lint for now:** `ruff format --check` wasn't included because `main.py` wasn't in Ruff's format style yet (it is now, after [section 19](#19-run-the-first-quality-checks)), and Pytest isn't included because there are no tests yet (Pytest fails when it finds no tests). Both can be added later; the full CI/CD pipeline is planned for Week 9.

### Push and watch the run

```zsh
git add .github/workflows/lint.yml
git commit -m "Add Ruff lint workflow"
git push

gh run list --limit 1     # find the new run's ID
gh run watch <run-id>     # follow it live until it finishes
gh run view <run-id>      # see the result, or add --log-failed to see why it failed
```

**Why:** Confirms the workflow actually passes on GitHub. A successful run shows `✓ Ruff` and *All checks passed!* in the log.

---

## 17. Set up JupyterLab

JupyterLab is an interactive environment where data scientists and ML engineers explore datasets, experiment with algorithms and visualize results.

### Check existing kernels

```zsh
uv run jupyter kernelspec list
```

**What:** Lists every Jupyter kernel installed on the machine and where each one is registered.
**Why:** Checks that no kernel named `hrflow-ai` already exists before registering one, so nothing gets overwritten.

### Register the project kernel

```zsh
uv run python -m ipykernel install \
  --user \
  --name hrflow-ai \
  --display-name "Python (HRFlow AI)"
```

**What:** Registers the project's `.venv` Python as a Jupyter **kernel**, the engine that runs notebook code.

| Option | Why |
|---|---|
| `uv run python -m ipykernel install` | Runs `ipykernel` from the project's `.venv`, so the kernel points to `.venv/bin/python3` |
| `--user` | Registers the kernel in your user folder (`~/Library/Jupyter/kernels/hrflow-ai/`), so every Jupyter on the Mac can see it, including Conda's and VS Code's |
| `--name hrflow-ai` | The kernel's internal ID (also its folder name) |
| `--display-name "Python (HRFlow AI)"` | The name shown in Jupyter's and VS Code's kernel pickers |

**Why:** Without this, notebooks might run in Conda's Python 3.13, which doesn't have the project's packages. With it, any notebook that selects **Python (HRFlow AI)** uses the project's Python 3.12 and its libraries (NumPy, pandas, and so on), no matter which Jupyter opens it.

To check it, run `uv run jupyter kernelspec list` again. `hrflow-ai` should appear in the list.

### Start JupyterLab

```zsh
uv run jupyter lab
```

**What:** Starts the JupyterLab server and opens it in the browser. It keeps running until you stop it with **Ctrl+C** in the terminal.
**Why:** This is where the project's exploration notebooks (in `notebooks/`) are written. When creating a notebook, select the **Python (HRFlow AI)** kernel.

Only one JupyterLab server is needed per project. To see which ones are running (and their URLs with login tokens), or to stop one:

```zsh
uv run jupyter server list
uv run jupyter server stop 8888   # stop the server on port 8888
```

If port 8888 is already taken, a second `jupyter lab` starts on 8889 instead, which usually means one is already running.

### Create the first notebook

Create `notebooks/01_python_environment.ipynb`:

1. In JupyterLab's file browser (left sidebar), open the `notebooks/` folder.
2. Choose **File → New → Notebook** and select the **Python (HRFlow AI)** kernel.
3. Right-click the new `Untitled.ipynb` → **Rename** → `01_python_environment.ipynb`.

Check that the top-right corner of the notebook shows **Python (HRFlow AI)**. If not, click it and choose that kernel.

**Why:**
- **In `notebooks/`:** keeps exploration work separate from application code (`backend/`, `machine_learning/`).
- **Numbered prefix (`01_`):** notebooks sort in the order they were written, so the learning path reads like chapters.
- **The project kernel:** the notebook runs on the project's Python 3.12 and packages. The kernel is saved in the notebook file, so it uses the same kernel the next time it opens.

> The notebook was created with an empty first cell and committed once it had content (see [section 19](#19-run-the-first-quality-checks)).

#### Creating it in VS Code instead

1. Press **Cmd+Shift+P** → **Create: New Jupyter Notebook**.
2. Click **Select Kernel** (top right) → **Jupyter Kernel** → **Python (HRFlow AI)**.
3. Save with **Cmd+S** into the `notebooks/` folder as `01_python_environment.ipynb`.

#### Pitfall: notebook created in the wrong folder

```zsh
find . -name "*.ipynb" -not -path "./.venv/*" -not -path "*/.ipynb_checkpoints/*" -exec ls -la {} \;
```

**What:** Lists every notebook in the project (skipping `.venv` and Jupyter's autosave folders) with its size and location.
**Why:** In VS Code, **New File** creates the file inside whichever folder is selected in the Explorer. Here, `01_python_environment.ipynb` was accidentally created inside `.vscode/`, which should only hold editor settings, and it was **0 bytes**. An empty `.ipynb` file isn't a valid notebook (a real one contains JSON with its cells and kernel), so it can show up blank or with an error.

**Fix:** delete the misplaced empty file and use the one in `notebooks/`:

```zsh
rm .vscode/01_python_environment.ipynb
```

To avoid it, click the `notebooks/` folder in the Explorer before creating a file, or use **Create: New Jupyter Notebook** and choose the folder when saving.

---

## 18. Update .gitignore

`.gitignore` was expanded to cover every part of the stack. The entries `uv init` generated (`build/`, `wheels/`, `*.egg-info`) were kept.

```gitignore
# Python
.venv/
__pycache__/
*.py[oc]
.pytest_cache/
.ruff_cache/
build/
wheels/
*.egg-info

# Environment variables
.env
.env.*
!.env.example

# Jupyter
.ipynb_checkpoints/

# React
node_modules/
dist/

# Machine learning
*.joblib
*.pkl
*.safetensors
mlruns/
.dvc/cache/

# Terraform
.terraform/
*.tfstate
*.tfstate.*

# macOS
.DS_Store
```

| Section | What's ignored | Why |
|---|---|---|
| Python | `.venv/`, `__pycache__/`, `*.pyc`/`*.pyo`, `.pytest_cache/`, `.ruff_cache/`, build output | Generated automatically and different on every machine; `uv sync` recreates `.venv` |
| Environment variables | `.env`, `.env.*` | Hold secrets (API keys, AWS credentials) that must **never** be committed |
| | `!.env.example` | The `!` re-includes this file: a template listing the variable names with no real values, so others know what to set |
| Jupyter | `.ipynb_checkpoints/` | Jupyter's autosave copies |
| React | `node_modules/`, `dist/` | Installed npm packages (very large; `npm install` recreates them) and the production build |
| Machine learning | `*.joblib`, `*.pkl`, `*.safetensors` | Trained model files: large binaries that Git handles badly. They'll be versioned with **DVC** and stored in **S3** |
| | `mlruns/` | MLflow's local experiment-tracking data |
| | `.dvc/cache/` | DVC's local copy of data and model files |
| Terraform | `.terraform/` | Downloaded provider plugins |
| | `*.tfstate`, `*.tfstate.*` | Terraform state, which can contain secrets and resource IDs. It will be stored remotely (S3) instead |
| macOS | `.DS_Store` | Finder's hidden folder-view files |

### Verify it

```zsh
git ls-files -ci --exclude-standard
git check-ignore -v .venv .env .env.example models/x.joblib
```

**What:**
- `git ls-files -ci --exclude-standard` lists files that are **already committed** but now match an ignore rule. `.gitignore` only affects untracked files, so a match here would still be in Git and need `git rm --cached <file>`. It printed nothing.
- `git check-ignore -v` shows which `.gitignore` line matches each path. `.env.example` matches the `!.env.example` line, which means it is **not** ignored. The others are ignored.

**Why:** Confirms the rules work as intended before committing.

---

## Quick start on a new machine

```zsh
git clone https://github.com/anisur-rahman/hrflow-ai-ml-fastapi-react.git
cd hrflow-ai-ml-fastapi-react
uv python install 3.12     # if Python 3.12 isn't installed yet
uv sync                    # creates .venv and installs all dependencies
source .venv/bin/activate  # optional — or prefix commands with `uv run`
```

---

## 19. Run the first quality checks

### Check the code

```zsh
uv run ruff check .
```

**What:** Lints every Python file **and notebook** in the project for errors and bad patterns.
**Why:** Catches bugs and style problems early. It found 3 issues, all in `notebooks/01_python_environment.ipynb`:

| Code | Meaning |
|---|---|
| `I001` | Import block is un-sorted (Ruff sorts imports alphabetically: `matplotlib`, `numpy`, `pandas`) |
| `F401` ×2 | `numpy` and `pandas` are imported but not used yet |

**Fix:**

- **`F401` in notebooks is ignored on purpose.** Notebooks usually import libraries in the first cell before later cells use them, so this rule only gives false alarms there. Added to `pyproject.toml`:

  ```toml
  [tool.ruff.lint.per-file-ignores]
  # Notebooks often import libraries in the first cell before later cells use them
  "*.ipynb" = ["F401"]
  ```

  The rule still applies to all `.py` files, where an unused import is a real mistake.

- **`I001` was auto-fixed:**

  ```zsh
  uv run ruff check --fix .
  ```

  `--fix` applies the fixes Ruff marks as safe (`[*]` in its output). Here it only reordered the imports.

Without this, the Lint workflow on GitHub would fail as soon as the notebook was pushed.

### Format the code

```zsh
uv run ruff format .
```

**What:** Rewrites files into Ruff's standard style (like the Black formatter): consistent quotes, spacing, line breaks and trailing commas.
**Why:** Everyone's code looks the same, so diffs only show real changes. It reformatted 2 files:

- **`main.py`:** short lists and `print(...)` calls that fit within 88 characters were joined onto one line, and trailing commas were added to multi-line lists.
- **`docs/setup-commands.md`:** Ruff also formats Python code blocks inside Markdown, so the `main.py` example in [section 15](#15-write-and-run-the-first-python-program) was updated to match.

To check formatting without changing anything (useful in CI), run `uv run ruff format --check .`.

### Run the application again

```zsh
uv run python main.py
```

**Why:** Formatting should never change behavior. The output was identical to before.

### Commit the changes

```zsh
git add main.py pyproject.toml docs/setup-commands.md notebooks/01_python_environment.ipynb
git commit -m "Configure Python code quality tools"
git push origin main
```

**Why specific files instead of `git add .`:** `git add .` stages everything in the folder. Naming the files makes sure nothing unexpected is committed. If there's nothing to commit, Git says `nothing to commit, working tree clean`.

The notebook was committed here for the first time, now that it has content. The plot it creates is saved inside the notebook file, so it's visible on GitHub.
