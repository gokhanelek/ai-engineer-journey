FROM python:3.13-slim

# uv binary from the official image
COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/app/.venv/bin:$PATH" \
    PORT=8000 \
    DATABASE_URL=sqlite+aiosqlite:////data/notes.db

WORKDIR /app

# 1) Dependencies first: this layer stays cached until the lock file changes
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# 2) Application code
COPY alembic.ini ./
COPY migrations ./migrations
COPY app ./app

# Run as a non-root user; /data holds the SQLite file
RUN useradd --create-home appuser && mkdir /data && chown appuser /data
USER appuser

EXPOSE 8000

# Apply migrations, then start the server on the port the platform gives us
CMD ["sh", "-c", "alembic upgrade head && fastapi run app/api.py --host 0.0.0.0 --port ${PORT}"]
