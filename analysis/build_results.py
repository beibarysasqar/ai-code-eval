import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent.parent
REPORTS = ROOT / "reports"


def read_reports():
    rows = []
    for xml_path in sorted(REPORTS.glob("*/p*.xml")):
        model, problem = xml_path.parent.name, xml_path.stem
        for case in ET.parse(xml_path).getroot().iter("testcase"):
            status = "passed"
            for tag in ("failure", "error", "skipped"):
                if case.find(tag) is not None:
                    status = tag
            rows.append({
                "model": model,
                "problem": problem,
                "test": case.get("name"),
                "status": status,
                "time": float(case.get("time", 0)),
            })
    return pd.DataFrame(rows, columns=["model", "problem", "test", "status", "time"])


def read_statuses():
    frames = [pd.read_csv(path).assign(model=path.parent.name)
              for path in REPORTS.glob("*/status.csv")]
    return pd.concat(frames) if frames else pd.DataFrame(columns=["problem", "status", "model"])


def expected_counts():
    # collecting doesn't execute solutions: load() is only called inside the tests
    out = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "tests"],
                         capture_output=True, text=True, cwd=ROOT).stdout
    counts = Counter(line.split("::")[0][len("tests/test_"):-3]
                     for line in out.splitlines() if "::" in line)
    return pd.Series(counts, name="expected")


def lint_counts(cmd, column, results_key=None):
    # both tools exit with 1 when they find something, so returncode is not checked
    out = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT).stdout
    findings = json.loads(out)
    if results_key:
        findings = findings[results_key]
    files = [Path(item["filename"]) for item in findings]
    keys = pd.DataFrame([(f.parent.name, f.stem) for f in files], columns=["model", "problem"])
    return keys.value_counts().rename(column).reset_index()


def build_table(tests, statuses, expected):
    tests = tests.assign(ok=tests["status"] == "passed")
    per_problem = tests.groupby(["model", "problem"]).agg(
        passed=("ok", "sum"), tests_total=("ok", "size"), runtime_s=("time", "sum")
    ).reset_index()

    table = statuses.merge(per_problem, on=["model", "problem"], how="outer")
    table["status"] = table["status"].fillna("ok")
    # no XML (timeout / OOM kill): every test of this problem counts as failed
    missing = table["tests_total"].isna()
    # pandas 3 refuses to assign an empty selection into an int column, so only when needed
    if missing.any():
        table.loc[missing, "tests_total"] = table.loc[missing, "problem"].map(expected)
        table.loc[missing, "passed"] = 0

    table["tests_total"] = table["tests_total"].astype(int)
    table["passed"] = table["passed"].astype(int)
    table["failed"] = table["tests_total"] - table["passed"]
    table["pass_rate"] = (table["passed"] / table["tests_total"]).round(3)
    table["runtime_s"] = table["runtime_s"].round(3)
    return table


def main():
    if not REPORTS.exists():
        sys.exit("no reports/ folder, run scripts/run_all.py first")

    tests = read_reports()
    table = build_table(tests, read_statuses(), expected_counts())
    py = sys.executable
    bandit = lint_counts([py, "-m", "bandit", "-r", "solutions", "-f", "json", "-q"],
                         "bandit_issues", results_key="results")
    ruff = lint_counts([py, "-m", "ruff", "check", "solutions", "--output-format", "json"],
                       "ruff_issues")
    for counts in (bandit, ruff):
        table = table.merge(counts, on=["model", "problem"], how="left")
    table[["bandit_issues", "ruff_issues"]] = (
        table[["bandit_issues", "ruff_issues"]].fillna(0).astype(int)
    )

    columns = ["model", "problem", "status", "tests_total", "passed", "failed",
               "pass_rate", "runtime_s", "bandit_issues", "ruff_issues"]
    table = table[columns].sort_values(["model", "problem"])
    table.to_csv(ROOT / "results.csv", index=False)
    print(f"wrote results.csv ({len(table)} rows)\n")
    print_summary(table, tests)


def print_summary(table, tests):
    # sum over tests, not mean of per-problem rates: problems have different test counts
    by_model = table.groupby("model")[["passed", "tests_total"]].sum()
    by_model["pass_rate"] = (by_model["passed"] / by_model["tests_total"]).round(3)
    print(by_model.sort_values("pass_rate", ascending=False).to_string(), "\n")

    failing = tests[tests["status"] != "passed"]
    top = (failing["problem"] + "::" + failing["test"]).value_counts().head(5)
    print("most failed tests (number of models):")
    print(top.to_string() if len(top) else "none, every test passed")


if __name__ == "__main__":
    main()
