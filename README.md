# AutoFix: a self-correcting coding agent

AutoFix writes or repairs Python code, runs it in a sandbox, reads the errors and tries again (up to 3 attempts). In CI, it opens a pull request with the fix for a human to review.

![AutoFix demo](docs/autofix-demo.gif)

## What it does

| Mode | Input | Output |
|---|---|---|
| Task | A request in plain English | Working code, its output and any charts |
| File | A broken Python file | Fixed code |
| CI | A folder with failing tests | A diff, and a pull request on GitHub |

## How it works

Task and file modes (a LangGraph loop):

```mermaid
flowchart LR
    A[Task or broken file] --> B[Gemini writes code]
    B --> C[Run code and asserts in E2B]
    C -->|pass| D[Result]
    C -->|fail, under 3 attempts| B
    C -->|3rd failure| E[Report failure]
```

CI mode:

```mermaid
flowchart LR
    A[Push to main] --> B{Tests pass?}
    B -->|yes| C[Nothing to do]
    B -->|no| D[Find imported source files]
    D --> E[Gemini proposes a fix]
    E --> F[Run all tests in E2B]
    F -->|fail, under 3 attempts| E
    F -->|pass| G[Open pull request]
    G --> H[Human reviews and merges]
```

## Design choices

- **Sandboxed execution:** generated code and proposed fixes run in E2B, never on your machine.
- **Checks, not just "no crash":** task and file modes run assert statements against the code. You can supply your own, which is more reliable than generated ones.
- **Checks are written once** and reused, so a retry cannot weaken them.
- **Test files are never edited** by the agent in CI mode.
- **Model fallback:** if the first Gemini model fails, a second one is tried.
- **Human in the loop:** the agent opens a pull request and never merges it.

## Setup

You need Python 3.12 or newer, a Gemini API key and an E2B API key.

```bash
git clone https://github.com/Asdr30/Auto_Fix_agent.git
cd Auto_Fix_agent
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file (never commit it):

```
GOOGLE_API_KEY=your_key
E2B_API_KEY=your_key
```

## Usage

```bash
python -m agent.graph                  # task mode
python -m agent.graph broken.py        # file mode
python -m inputs.ci failing_repo       # CI mode, shows the diff only
python -m inputs.ci failing_repo --write   # CI mode, saves a passing fix
python -m evals.run                    # evaluation
```

In task and file modes you can enter an example such as `assert binpow(2, 10) == 1024`, or press Enter to use generated checks. Each run saves its code and charts to `outputs/`.

## GitHub Actions

The workflow in `.github/workflows/autofix.yml` runs on every push to `main`, and can be started manually. It tests `failing_repo`.

1. Add `GOOGLE_API_KEY` and `E2B_API_KEY` as repository secrets.
2. Under Settings → Actions → General, allow read and write permissions, and allow Actions to create pull requests.

## Evaluation

Each task has a buggy function and hidden tests the agent never sees.

| Tasks | Fixed | False passes |
|---|---|---|
| 7 | 6 (86%) | 0 |

This is a single run on a small set, so treat it as an early signal, not a benchmark. A "false pass" means the agent reported success but the hidden tests failed.

## Project structure

```
agent/          code generation and the retry graph
sandbox/        E2B runner
inputs/         CI mode
evals/          tasks and scoring
failing_repo/   demo target for CI mode
.github/        workflow
```

## Limitations

- Python only.
- CI mode uploads only `.py` files, so projects needing data files or extra packages will not work.
- It looks only at files the tests import directly.
- The sandbox has internet access and no custom resource limits beyond E2B's defaults and a run timeout.
- The workflow's first test step runs on the GitHub runner, not in E2B. Use it only on code you trust.
- Passing checks do not prove the code is correct, so review every pull request.

## Planned

- A benchmark of 30 or more bugs, comparing 1 attempt with 3
- Better file location for larger repositories
- Network and resource restrictions
- A custom C++ sandbox
