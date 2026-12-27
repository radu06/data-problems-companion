# Data Problems You Will Actually Encounter — and How to Solve Them

Companion files for the book by **Radu Oprea**. First edition.

This repository contains 61 runnable Python examples and 77 small input files.
Problem numbers follow the reading order of the book, from **01 to 61**.
For example, `examples/problem_02.py` corresponds to Problem 02 and reads
input files whose names begin with `problem_02_`.

Each example contains the problem demonstration, a possible solution and
executable checks of the expected result. The sample data is illustrative.
Some examples deliberately produce an incorrect intermediate result or catch
an expected exception before verifying the correction.

## Get the files

Download the repository using **Code → Download ZIP** on GitHub and extract it,
or use your existing local clone. Open a terminal in the folder containing
**this README, `requirements.txt` and `verify_examples.py`**.

This is the repository root. Keep the CSV/JSON files there and the Python
examples in the `examples` subfolder. Run individual examples from the root,
because their input paths are relative to the current working directory.

## Install and verify

Use **Python 3.12**, available from [python.org](https://www.python.org/downloads/).
The commands below create a local virtual environment and use its Python
interpreter directly; activating the environment is optional.
An internet connection is needed to install the packages. Once installed,
the supplied examples run locally.

### Windows — PowerShell

Run these commands from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe verify_examples.py
```

If the `py` launcher is unavailable, check `python --version`. If it reports
Python 3.12, use `python -m venv .venv` for the first command. Continue with
the two `.\.venv\Scripts\python.exe` commands above.

### macOS or Linux — Terminal

Run these commands from the repository root:

```bash
python3.12 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python verify_examples.py
```

If your Python 3.12 installation is named `python3`, confirm it with
`python3 --version`, then use `python3 -m venv .venv` for the first command.
On Linux, if creating the environment reports that `venv` or `ensurepip`
is unavailable, install the virtual-environment component for your Python
installation and repeat that step.

### Expected result

The verifier prints `PASS` or `FAIL` for each example. A successful complete
run ends with:

```text
Result: 61/61 passed; 0 failed.
```

It also prints the Python, pandas and NumPy versions and the elapsed time.
See [VERIFICATION_RC3.txt](VERIFICATION_RC3.txt) for the recorded test results.

## Run one problem

From the repository root, run the script matching the number in the book.
For Problem 01:

**Windows — PowerShell**

```powershell
.\.venv\Scripts\python.exe examples/problem_01.py
```

**macOS or Linux — Terminal**

```bash
./.venv/bin/python examples/problem_01.py
```

Replace `01` with any two-digit problem number from `01` to `61`.
Successful individual examples normally finish without printing anything:
their `assert` statements check the expected results. An unexpected error
or a failed assertion produces a traceback and a nonzero exit code.

If you have already activated the virtual environment, the shorter commands
used in the book also work:

```bash
python examples/problem_01.py
python verify_examples.py
```

## How verification works

The verifier requires all 61 scripts, runs each one in a separate Python
process and sets its working directory to the companion root. This keeps
variables and pandas settings from leaking between examples. It continues
after a failed example and lists all failures at the end.

The default timeout is 60 seconds per example. To allow more time, append
`--timeout 120` to the verification command. The timeout is per example,
not for the entire suite.

**Keep assertions enabled.** Do not run these examples with Python's `-O`
or `-OO` options or with `PYTHONOPTIMIZE` enabled. These options disable
`assert` statements; the verifier refuses to run in that configuration.

| Exit code | Meaning |
| --- | --- |
| `0` | All 61 examples passed. |
| `1` | At least one example failed or timed out. |
| `2` | Setup error, such as a missing script, missing dependency or disabled assertions. |
| `130` | Verification was interrupted. |

## Files and problem groups

| Path | Contents |
| --- | --- |
| `examples/problem_01.py` through `examples/problem_61.py` | One complete script per problem. |
| `problem_*.csv` | 74 CSV input files in the repository root. |
| `problem_*.json` | 3 JSON input files in the repository root. |
| [verify_examples.py](verify_examples.py) | Runs and checks the complete suite. |
| [requirements.txt](requirements.txt) | Exact package versions used for the RC3 environment. |
| [VERIFICATION_RC3.txt](VERIFICATION_RC3.txt) | Test environment and recorded results. |
| [.gitignore](.gitignore) | Excludes local environments, caches and editor files from Git. |

| Book section | Problems |
| --- | --- |
| 1. Keys and Identity | 01–07 |
| 2. Joins and Population | 08–10 |
| 3. Values and Missingness | 11–18 |
| 4. Grain and Aggregation | 19–25 |
| 5. Cleaning and Equality | 26–28 |
| 6. Files and Schema Contracts | 29–41 |
| 7. Time and Ordering | 42–49 |
| 8. Time Zones and Civil Time | 50–53 |
| 9. Tool Semantics and Execution | 54–61 |

## Tested environment

RC3 was verified on Linux with the following environment:

| Component | Version |
| --- | --- |
| Python | 3.12.16 |
| pandas | 2.2.3 |
| NumPy | 2.3.5 |
| python-dateutil | 4.0.0 |
| pytz | 2026.6 |
| tzdata | 2026.6 |

`requirements.txt` pins the five packages to these versions. The other
modules used by the examples, such as `csv`, `json`, `decimal`, `pathlib`
and `sqlite3`, are part of Python's standard library.

No spreadsheet application, database server, API credentials or Parquet
engine is needed for this companion. SQL examples use in-memory SQLite;
spreadsheet, API and Parquet boundaries are modelled with the supplied
data and Python code.

## Troubleshooting

| What you see | What to check |
| --- | --- |
| `ModuleNotFoundError` or an import error | Run the installation command with the same `.venv` Python used to execute the examples. |
| `FileNotFoundError` for a CSV or JSON file | Run individual examples from the repository root. Extract the complete archive and keep input filenames unchanged. |
| A missing or unexpected example | Check that `examples` contains exactly `problem_01.py` through `problem_61.py`. Use the RC3 companion with the RC3 manuscript. |
| A refused run because assertions are disabled | Remove `-O`/`-OO`, unset `PYTHONOPTIMIZE` and run the verifier again. |
| A failed assertion | Use the pinned environment and the original input files. Keep the script number and full traceback when reporting the issue. |

For details on Python environments, see the official
[venv documentation](https://docs.python.org/3.12/library/venv.html).
