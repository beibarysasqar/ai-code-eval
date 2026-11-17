import importlib.util
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent


def load(problem):
    folder = ROOT / os.environ.get("SOLUTION_DIR", "reference")
    path = folder / f"{problem}.py"
    if not path.exists():
        pytest.fail(f"{problem}.py not found in {folder}")

    spec = importlib.util.spec_from_file_location(problem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
