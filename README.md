# ai-code-eval

Hidden pytest tests for 5 coding problems, used to check code written by AI models.
A model only sees the problem statement, its solutions run in Docker against the tests,
and the results go into `results.csv`.

## What is inside

| Path | What it does |
|------|--------------|
| `problems/` | Problem statements `p01.md` ... `p05.md` - the only thing a model sees. |
| `reference/` | My reference solutions, one function per file. |
| `solutions/<model>/` | AI solutions, collected by hand from the chat. |
| `tests/conftest.py` | Loads `pNN.py` from the folder in `SOLUTION_DIR` (default `reference`). |
| `tests/test_pNN.py` | Example from the statement, edge cases, invalid input, one large input where it matters. |
| `scripts/run_all.py` | Runs each solution file in its own container and writes JUnit XML to `reports/`. |
| `analysis/build_results.py` | Reads the XML, runs bandit and ruff on `solutions/`, writes `results.csv`. |
| `results.csv` | One row per model and problem: status, passed / failed tests, runtime, bandit and ruff counts. |
| `docs/defects.md` | Lists real failures with steps, cause and bug type. |
| `Dockerfile` | Builds the test image: Python 3.12, pytest, the tests. Solutions are mounted, not copied. |
| `.github/workflows/tests.yml` | Runs ruff and the tests against `reference/` on Python 3.12 and 3.13. |

## Requirements

- Python 3.12
- Docker Desktop (only for AI solutions)

## How to run

```bash
python3 -m venv .venv && source .venv/bin/activate   # local env for reference tests
pip install -r requirements.txt       # pytest, pandas, bandit, ruff
pytest                                # tests against reference/ only
docker build -t ai-tests .            # build the test image once
python scripts/run_all.py             # run every solutions/<model>/pNN.py in Docker
python analysis/build_results.py      # build results.csv and print pass rate per model
```

Run order matters: `build_results.py` reads `reports/` written by `run_all.py`.
AI solutions are never run outside Docker, and never in CI.

Every container runs with `--network none`, 256 MB memory, 1 CPU, 5 s per test and
60 s per container. The last limit is needed because the pytest timeout can't stop code
that is stuck inside a C function, so the container is killed from outside.

## Results

Last run: 2026-11-28, 3 models x 5 problems, 15 solutions. Full table in `results.csv`.

| `model`   | `passed` | `tests_total` | `pass_rate` | `bandit_issues` | `ruff_issues` |
|-----------|---------:|--------------:|------------:|----------------:|--------------:|
| `model_a` |       35 |            35 |         1.0 |               0 |             6 |
| `model_b` |       35 |            35 |         1.0 |               0 |             6 |
| `model_c` |       35 |            35 |         1.0 |               0 |             2 |

No test failed, no container timed out. 12 of the 14 ruff findings are `W292`
(no newline at end of file), the other 2 are `I001` (unsorted imports).
