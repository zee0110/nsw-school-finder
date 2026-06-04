"""Routes: server-rendered pages plus a small JSON API."""
from flask import Blueprint, abort, jsonify, render_template, request

from app import data

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    """Search page with filters and results table."""
    query = request.args.get("q", "")
    sector = request.args.get("sector", "")
    level = request.args.get("level", "")

    results = data.search_schools(query=query, sector=sector, level=level)

    return render_template(
        "index.html",
        schools=results,
        query=query,
        sector=sector,
        level=level,
        sectors=data.all_sectors(),
        levels=data.all_levels(),
        total=len(results),
    )


@bp.get("/school/<int:code>")
def school_detail(code: int):
    """Detail page for a single school."""
    school = data.get_school(code)
    if school is None:
        abort(404)
    return render_template("detail.html", school=school)


@bp.get("/api/schools")
def api_schools():
    """JSON API mirroring the search — useful for a JS frontend or integrations."""
    query = request.args.get("q", "")
    sector = request.args.get("sector", "")
    level = request.args.get("level", "")
    results = data.search_schools(query=query, sector=sector, level=level)
    return jsonify({"total": len(results), "schools": [s.to_dict() for s in results]})


@bp.get("/health")
def health():
    return jsonify({"status": "ok"})


@bp.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404
