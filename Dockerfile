# ---- builder ----
FROM python:3.12-slim AS builder
WORKDIR /app

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

# Install Poetry + export plugin
RUN pip install --no-cache-dir \
    poetry==2.2.1 \
    poetry-plugin-export


# Copy dependency files first (better caching)
COPY pyproject.toml poetry.lock* ./

# Export requirements from Poetry to a deterministic requirements.txt
RUN poetry export -f requirements.txt --without-hashes -o requirements.txt

# ---- runtime ----
FROM python:3.12-slim AS runtime
WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

# Create non-root user
RUN addgroup --system app && adduser --system --ingroup app app

# Install dependencies
COPY --from=builder /app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy app code
COPY app /app/app

USER app
EXPOSE 8080

# Uvicorn in prod: no reload
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
