# Agent Guide for Live ELO TG System

This documentation provides guidelines for AI agents and developers working on the Live ELO TG System.

## Project Overview

This is a Python-based system consisting of:
1.  **Web Interface**: A Flask application (`src/live_elo/web.py`) for viewing stats and rankings.
2.  **Telegram Bot**: An async bot (`src/live_elo/bot.py`) using `python-telegram-bot` for match reporting.
3.  **Admin Bot**: A management bot (`src/live_elo/admin_bot.py`) for syncing ELOs to admin titles in groups.
4.  **Shared Database**: SQLite (`ratings.db`) accessed via `src/live_elo/database.py`.

## Tooling & Setup

-   **Manager**: `uv` (Unified Python packaging).
-   **Language**: Python 3.9+
-   **Dependencies**: Managed in `pyproject.toml`.

### 1. Install Dependencies
```bash
uv sync
```

### 2. Run the Applications

**Web Interface (Flask):**
```bash
export PYTHONPATH=src
uv run python -m live_elo.web
```
*Runs on http://0.0.0.0:5000 by default.*

**Telegram Bot (Main):**
```bash
export PYTHONPATH=src
uv run python -m live_elo.bot
```
*Requires `LELO_BOT_TOKEN` and `LELO_BOT_USERNAME` in `.env`.*

**Admin Bot:**
```bash
export PYTHONPATH=src
uv run python -m live_elo.admin_bot
```
*Requires `ADMIN_BOT_TOKEN` and `ADMIN_BOT_USERNAME` in `.env`.*

## Testing & Quality

### Running Tests
```bash
uv run pytest
```

### Linting & Formatting
```bash
uv run ruff check src
uv run mypy src
```

## Code Style & Conventions

-   **Structure**: Source code in `src/live_elo/`. Tests in `tests/`.
-   **Database**:
    -   Use `Database` class.
    -   Bots use `run_in_executor` for DB calls to avoid blocking the event loop.
    -   Web app uses direct connection or `Database` class (ensure path consistency).
-   **Type Hinting**: strict compliance with `mypy`.
-   **Formatting**: `ruff` defaults.

## Git Workflow
-   Do not commit secrets (`.env`, `ratings.db`).
-   Keep `uv.lock` in sync.
