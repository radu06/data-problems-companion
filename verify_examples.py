#!/usr/bin/env python3
"""Run all 61 companion examples for Data Problems, Edition 1.0.

Place this file beside the CSV/JSON inputs and the examples directory.
Run: python verify_examples.py
An absolute or relative path to this script also works from another directory.
Each example runs in a separate Python process with the companion folder as
its working directory, so pandas options and variables cannot leak between
examples. The examples require pandas and NumPy.

Exit codes: 0 = all 61 passed; 1 = at least one failed; 2 = setup error;
130 = interrupted. Python optimization (-O, -OO or PYTHONOPTIMIZE) is refused
because it would disable the assertions that verify the examples.
"""

import argparse
import importlib
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import time


EXPECTED_SCRIPTS = tuple("problem_{:02d}.py".format(i) for i in range(1, 62))


def positive_seconds(value):
    """Accept only a finite, positive timeout."""
    try:
        seconds = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("timeout must be a positive number")
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError("timeout must be finite and greater than zero")
    return seconds


def show_output(output):
    """Indent captured output, including partial output from a timeout."""
    if isinstance(output, bytes):
        output = output.decode("utf-8", errors="replace")
    if output:
        for line in output.rstrip().splitlines():
            print("    " + line)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--timeout", type=positive_seconds, default=60.0,
                        metavar="SECONDS", help="timeout per example (default: 60)")
    args = parser.parse_args(argv)

    if sys.flags.optimize:
        print("ERROR: Python optimization disables assert statements. "
              "Remove -O/-OO and unset PYTHONOPTIMIZE before running this verifier.",
              file=sys.stderr)
        return 2

    root = Path(__file__).resolve().parent
    examples = root / "examples"
    missing = [name for name in EXPECTED_SCRIPTS if not (examples / name).is_file()]
    unexpected = sorted(p.name for p in examples.glob("problem_*.py")
                        if p.name not in EXPECTED_SCRIPTS)
    if missing or unexpected:
        print("ERROR: RC3 requires exactly problem_01.py through problem_61.py "
              "in the examples directory.", file=sys.stderr)
        if missing:
            print("Missing: " + ", ".join(missing), file=sys.stderr)
        if unexpected:
            print("Unexpected: " + ", ".join(unexpected), file=sys.stderr)
        return 2

    print("Data Problems - Edition 1.0 RC3 companion verification", flush=True)
    print("Python: " + platform.python_version())
    for package in ("pandas", "numpy"):
        try:
            module = importlib.import_module(package)
        except ImportError as exc:
            print("ERROR: Cannot import {}: {}".format(package, exc), file=sys.stderr)
            print("Install pandas and numpy in the same Python environment "
                  "used to run this script.", file=sys.stderr)
            return 2
        print("{}: {}".format(package, module.__version__))
    print("Assertions enabled; each example runs in a separate process.", flush=True)

    child_env = os.environ.copy()
    child_env.pop("PYTHONOPTIMIZE", None)
    child_env["PYTHONUTF8"] = "1"
    child_env["PYTHONIOENCODING"] = "utf-8"
    failures = []
    started = time.monotonic()
    try:
        for name in EXPECTED_SCRIPTS:
            try:
                result = subprocess.run(
                    [sys.executable, "-u", "-B", str(examples / name)],
                    cwd=root,
                    env=child_env,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=args.timeout,
                    check=False,
                )
            except subprocess.TimeoutExpired as exc:
                failures.append(name)
                print("FAIL {} (timeout after {:g} seconds)".format(name, args.timeout),
                      flush=True)
                show_output(exc.stdout)
            except OSError as exc:
                failures.append(name)
                print("FAIL {} (could not start Python: {})".format(name, exc), flush=True)
            else:
                if result.returncode:
                    failures.append(name)
                    print("FAIL {} (exit code {})".format(name, result.returncode), flush=True)
                else:
                    print("PASS " + name, flush=True)
                show_output(result.stdout)
    except KeyboardInterrupt:
        print("\nInterrupted; verification did not complete.", file=sys.stderr)
        return 130

    total = len(EXPECTED_SCRIPTS)
    passed = total - len(failures)
    print("\nResult: {}/{} passed; {} failed.".format(passed, total, len(failures)))
    print("Elapsed: {:.2f} seconds.".format(time.monotonic() - started))
    if failures:
        print("Failed examples: " + ", ".join(failures))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
