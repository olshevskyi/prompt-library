# Prompt Library

[![CI](https://github.com/olshevskyi/prompt-library/actions/workflows/ci.yml/badge.svg)](https://github.com/olshevskyi/prompt-library/actions/workflows/ci.yml)

My first Python project: an app to save, tag and filter prompts I use with LLMs.

- `api/` - REST API (FastAPI, SQLAlchemy, SQLite, Pydantic, pytest)
- `ui/` - Angular client for the API

![UI](docs/screenshots/ui-light.png)

## What it can do

- create, read, update (partial PATCH) and delete prompts
- filter by category, favorite and tag
- paginate with `limit` / `offset`
- tags are a separate table (many-to-many), shared between prompts
- Swagger docs at `/docs`

## Run it

Needs [uv](https://docs.astral.sh/uv/) and Node.js.

```bash
# API -> http://127.0.0.1:8000
cd api
uv sync
uv run fastapi dev app/main.py

# UI -> http://localhost:4300 (in a second terminal)
cd ui
npm install
npm start
```

## Tests and checks

```bash
cd api
uv run pytest
uv run ruff check .
uv run pyright
```

CI runs the same on every push.

## Screenshots

![Swagger](docs/screenshots/swagger.png)

| Light | Dark |
|-------|------|
| ![Light](docs/screenshots/ui-light.png) | ![Dark](docs/screenshots/ui-dark.png) |
