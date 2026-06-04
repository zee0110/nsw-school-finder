# NSW School Finder

A **full-stack web application** for searching NSW schools by name, suburb, sector, and
level — built with **Flask**, server-rendered Jinja templates, a responsive CSS frontend,
and a companion JSON API. Fully tested and containerised.

> Built as a portfolio project to demonstrate full-stack web development: the application
> factory pattern, blueprints, server-side rendering, a clean separation of data/routes/UI,
> a JSON API, and a complete test suite.

---

## What it demonstrates

- **Full-stack architecture** — Flask backend with the application-factory pattern and
  blueprints, server-rendered Jinja2 templates, and a responsive hand-written CSS frontend.
- **Search + filtering UI** — free-text search across name/suburb plus sector and level
  filters, with a results table and per-school detail pages.
- **Dual interface** — the same search logic serves both the HTML pages and a JSON API
  (`/api/schools`), showing how to expose a backend to both humans and machines.
- **Separation of concerns** — data/query logic (`data.py`) is independent of routing
  (`routes.py`) and presentation (templates), so the core is unit-testable.
- **Error handling** — custom 404 page, proper status codes.
- **Testing** — 15 tests covering the data layer, HTML routes, the JSON API, and the
  404 path.
- **Production-ready** — gunicorn WSGI entry point and a Dockerfile.

---

## Screens

- **Search page** (`/`) — filter form + results table.
- **School detail** (`/school/<code>`) — full details + a map link.
- **JSON API** (`/api/schools`) — same filters, returns JSON.

## Quick start

```bash
pip install -r requirements-dev.txt
python wsgi.py
# open http://127.0.0.1:5000
```

## Run with Docker (gunicorn)

```bash
docker build -t nsw-school-finder .
docker run --rm -p 8000:8000 nsw-school-finder
# open http://localhost:8000
```

## JSON API example

```bash
curl "http://localhost:8000/api/schools?sector=Government&level=Secondary"
```

```json
{
  "total": 5,
  "schools": [
    {"code": 1002, "name": "Sydney Secondary College", "suburb": "Sydney", ...}
  ]
}
```

## Tests

```bash
pytest --cov=app
```

## Project structure

```
nsw-school-finder/
├── app/
│   ├── __init__.py       # application factory
│   ├── data.py           # school dataset + search logic (tested)
│   ├── routes.py         # HTML routes + JSON API + error handlers
│   ├── templates/        # Jinja2: base, index, detail, 404
│   └── static/style.css  # responsive stylesheet
├── tests/                # 15 tests (data + routes + API)
├── wsgi.py               # gunicorn entry point
├── Dockerfile
└── .github/workflows/ci.yml
```

## Notes on scope

The school dataset is **illustrative sample data** modelled on the data.NSW schools master
dataset (school name, suburb, sector, level, enrolments, coordinates). The search logic
transfers directly to the real dataset — only the data source would change.

## License

MIT
