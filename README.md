# ai-code-eval

Hidden pytest tests for 10 small coding problems, used to check code written by AI models.
A model only sees the problem statement from `problems/`. Its solutions are run in Docker
against the tests, and the results are collected into `results.csv`.

## Layout

- `problems/` - problem statements (this is what goes into the prompt)
- `reference/` - my reference solutions
- `solutions/<model>/` - AI solutions, collected by hand
- `tests/` - the hidden tests, `conftest.py` loads a solution from `SOLUTION_DIR`
- `scripts/run_all.py` - runs every solution in its own container
- `analysis/build_results.py` - builds `results.csv`
- `docs/defects.md` - failures with type and cause

## Run locally (reference solutions only)

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Run AI solutions in Docker

Put files into `solutions/<model>/p01.py` ... `p10.py`, then:

```
docker build -t ai-tests .
python scripts/run_all.py
python analysis/build_results.py
```

Each solution file gets its own container: no network, 256 MB memory, 1 CPU,
5 s per test and 60 s per container. The last limit is needed because the pytest
timeout can't interrupt code that is stuck inside a C function.

## CI

GitHub Actions runs `ruff check` and the tests against `reference/` on Python 3.12 and 3.13.
AI solutions are never run in CI.

## Results

- `results.csv` - one row per model and problem: status, tests passed/failed, pass rate,
  runtime, bandit and ruff findings
- `reports/` - raw JUnit XML from the last run (not in git)
- `docs/defects.md` - every real failure with its type and cause
