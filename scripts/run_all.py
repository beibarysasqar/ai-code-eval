import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).parent.parent
IMAGE = "ai-tests"
PROBLEMS = [f"p{n:02d}" for n in range(1, 11)]
# pytest --timeout can't stop code stuck inside C (e.g. max(s, key=s.count)),
# so every container also gets a hard limit and is killed from outside
CONTAINER_TIMEOUT = 60


def run_one(model, problem):
    reports = ROOT / "reports" / model
    reports.mkdir(parents=True, exist_ok=True)
    xml_path = reports / f"{problem}.xml"
    xml_path.unlink(missing_ok=True)

    name = f"ai-tests-{model}-{problem}"
    cmd = [
        "docker", "run", "--rm", "--name", name,
        "--network", "none", "--memory", "256m", "--cpus", "1",
        "-v", f"{ROOT / 'solutions' / model}:/app/solution:ro",
        "-v", f"{reports}:/app/reports",
        "-e", "SOLUTION_DIR=/app/solution",
        IMAGE,
        "pytest", f"tests/test_{problem}.py", "-q",
        "--timeout=5", f"--junitxml=/app/reports/{problem}.xml",
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=CONTAINER_TIMEOUT)
    except subprocess.TimeoutExpired:
        # killing the docker client doesn't stop the container itself
        subprocess.run(["docker", "kill", name], capture_output=True)
        return "TIMEOUT"
    if not xml_path.exists():
        return f"NO_REPORT (exit {proc.returncode})"
    return xml_path


def count(xml_path):
    suite = ET.parse(xml_path).getroot().find("testsuite")
    total = int(suite.get("tests"))
    failed = int(suite.get("failures"))
    errors = int(suite.get("errors"))
    skipped = int(suite.get("skipped"))
    return total - failed - errors - skipped, failed, errors


def main():
    check = subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True)
    if check.returncode != 0:
        sys.exit(f"image {IMAGE} not found, run: docker build -t {IMAGE} .")

    models = sorted(p.name for p in (ROOT / "solutions").iterdir()
                    if p.is_dir() and not p.name.startswith("."))
    for model in models:
        passed = failed = errors = 0
        problems_left = []
        # killed containers leave no XML, build_results.py reads the reason from here
        status_lines = ["problem,status"]
        for problem in PROBLEMS:
            result = run_one(model, problem)
            if isinstance(result, str):
                problems_left.append(f"{problem} {result}")
                status_lines.append(f"{problem},{result}")
                continue
            status_lines.append(f"{problem},ok")
            p, f, e = count(result)
            passed, failed, errors = passed + p, failed + f, errors + e
        (ROOT / "reports" / model / "status.csv").write_text("\n".join(status_lines) + "\n")
        line = f"{model}: passed {passed} / failed {failed} / errors {errors}"
        if problems_left:
            line += "  [" + ", ".join(problems_left) + "]"
        print(line, flush=True)


if __name__ == "__main__":
    main()
