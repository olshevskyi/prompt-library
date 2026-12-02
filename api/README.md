# Prompt Library API

FastAPI + SQLAlchemy + SQLite.

## Run

```bash
uv sync
uv run fastapi dev app/main.py
```

Swagger: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path | |
|--------|------|-|
| POST | `/prompts` | create (201) |
| GET | `/prompts` | list, filters: `category`, `favorite`, `tag`, `limit` (1-100), `offset` |
| GET | `/prompts/{id}` | get one (404 if not found) |
| PATCH | `/prompts/{id}` | update only the fields you send |
| DELETE | `/prompts/{id}` | delete (204) |

Example:

```bash
curl -X POST http://127.0.0.1:8000/prompts \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug report triage", "body": "Classify this bug report by severity.", "category": "dev", "tags": ["triage", "python"]}'
```

## Structure

```
app/
  main.py        app, router, creates tables on startup
  database.py    engine, session, get_db
  models.py      SQLAlchemy tables (prompts, tags, prompt_tags)
  schemas.py     Pydantic models
  crud.py        database queries
  routers/       endpoints
tests/           pytest, in-memory SQLite
```

## Notes

- Tags are in their own table with a link table `prompt_tags`, not a comma-separated column, so they can be filtered and reused.
- PATCH uses `exclude_unset`, so fields you don't send stay the same. `null` is ignored.
- The list endpoint uses `selectinload` for tags, otherwise every prompt would make its own query for tags (N+1).
- Deleting a prompt doesn't delete its tags, other prompts can use them.
- Tests use an in-memory database through `dependency_overrides`, so they don't touch `prompts.db`.

## TODO

See [ROADMAP.md](ROADMAP.md): templates with `{{variables}}`, search, Alembic migrations.
