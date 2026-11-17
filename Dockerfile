FROM python:3.12-slim

# solutions are mounted read-only, so don't try to write __pycache__ there
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir $(grep -E '^pytest' requirements.txt)

COPY pyproject.toml .
COPY tests/ tests/
