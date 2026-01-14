# Agent Guide for Live ELO TG System

This documentation provides guidelines for AI agents and developers working on the Live ELO TG System. It covers build commands, testing procedures, and code style conventions.

## Project Overview

This is a Python-based system consisting of:
1.  **Web Interface**: A Flask application (`app.py`) for viewing stats and rankings.
2.  **Telegram Bot**: An async bot (`lelo_bot.py`) using `python-telegram-bot` for reporting matches and registering users.
3.  **Shared Database**: SQLite (`ratings.db`) accessed via `database.py`.

## Tooling & Setup

-   **Language**: Python 3.9+
-   **Dependency Management**: `pip` (standard).
    -   *Note*: A `requirements.txt` should be maintained. If missing, please infer dependencies from imports (e.g., `flask`, `python-telegram-bot`, `python-dotenv`).
-   **Formatting**: `black`
-   **Linting**: `ruff` or `flake8`
-   **Testing**: `pytest`

## Build & Run Commands

### 1. Install Dependencies
If `requirements.txt` exists:
```bash
pip install -r requirements.txt
```
Otherwise, ensure core packages are installed:
```bash
pip install flask python-telegram-bot python-dotenv
```

### 2. Run the Applications
The web app and bot run as separate processes.

**Web Interface (Flask):**
```bash
python app.py
```
*Runs on http://0.0.0.0:5000 by default.*

**Telegram Bot:**
```bash
python lelo_bot.py
```
*Requires `LELO_BOT_TOKEN` and `LELO_BOT_USERNAME` in `.env`.*

## Testing

There is currently no test suite. Agents should create tests using `pytest` when modifying code.

### Running Tests
To run all tests:
```bash
pytest
```

To run a single test file:
```bash
pytest tests/test_filename.py
```

To run a specific test case:
```bash
pytest tests/test_filename.py::test_function_name
```

**Testing Guidelines:**
-   Place tests in a `tests/` directory.
-   Use `pytest` fixtures for database setup/teardown (use in-memory SQLite for tests).
-   Mock external services like Telegram API using `unittest.mock.AsyncMock`.

## Code Style & Conventions

### 1. General Formatting
-   **Indentation**: 4 spaces.
-   **Line Length**: 88 characters (Black default) or 79 (PEP 8).
-   **Quotes**: Double quotes `"` preferred over single quotes `'` for strings, consistent with Black.

### 2. Imports
Group imports in the following order (separated by a blank line):
1.  Standard Library (e.g., `os`, `logging`, `sqlite3`, `typing`)
2.  Third-party Libraries (e.g., `flask`, `telegram`, `dotenv`)
3.  Local Application Imports (e.g., `database`, `elo`)

**Example:**
```python
import os
import logging
from typing import Optional

from flask import Flask
from telegram import Update

from database import Database
```

### 3. Type Hinting
-   Use Python type hints for all function arguments and return values.
-   Use `typing` module (e.g., `List`, `Dict`, `Optional`, `Final`) or standard types (Python 3.9+).
-   **Goal**: Code should be compliant with `mypy`.

**Example:**
```python
def get_user_by_name(self, name: str, surname: str) -> Optional[tuple]:
    ...
```

### 4. Naming Conventions
-   **Variables/Functions**: `snake_case` (e.g., `calculate_elo`, `user_id`).
-   **Classes**: `PascalCase` (e.g., `Database`, `EloRating`).
-   **Constants**: `UPPER_CASE` (e.g., `TOKEN`, `DEFAULT_ELO`).
-   **Private Members**: Prefix with underscore `_` (e.g., `_connect_db`).

### 5. Error Handling
-   Use specific exception types (e.g., `sqlite3.IntegrityError`) rather than bare `except:`.
-   Wrap database operations in try/except blocks where necessary.
-   Log errors using the `logging` module, not `print()`.

### 6. Asynchronous Code
-   The Telegram bot is async. Ensure all handlers are `async def`.
-   Use `await` for all async calls.
-   Blocking I/O (like database calls) is currently done synchronously in `database.py`. If high load is expected, consider making database calls async or running them in an executor.

### 7. Database Patterns
-   Use the `Database` class in `database.py`.
-   Always use parameterized queries (`?` placeholder) to prevent SQL injection.
-   **NEVER** use f-strings for SQL queries involving user input.

**Correct:**
```python
self.cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
```

**Incorrect:**
```python
self.cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")  # SQL Injection risk
```

## Documentation
-   Add docstrings to all public modules, classes, and methods (Google or Sphinx style).
-   Update `README.md` if architectural changes are made.

## Git Workflow
-   Write clear, imperative commit messages (e.g., "Add user registration", "Fix ELO calculation bug").
-   Do not commit secrets (`.env`, `*.db` if it contains real data).
