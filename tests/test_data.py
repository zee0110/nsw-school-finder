"""Unit tests for the data/search layer."""
from app import data


def test_search_no_filters_returns_all():
    assert len(data.search_schools()) == len(data.SCHOOLS)


def test_search_by_suburb():
    results = data.search_schools(query="parramatta")
    assert all("Parramatta" in s.suburb or "parramatta" in s.name.lower() for s in results)
    assert len(results) >= 1


def test_search_by_name():
    results = data.search_schools(query="grammar")
    assert any("Grammar" in s.name for s in results)


def test_filter_by_sector():
    results = data.search_schools(sector="Catholic")
    assert all(s.sector == "Catholic" for s in results)


def test_filter_by_level():
    results = data.search_schools(level="Primary")
    assert all(s.level == "Primary" for s in results)


def test_combined_filters():
    results = data.search_schools(sector="Government", level="Secondary")
    assert all(s.sector == "Government" and s.level == "Secondary" for s in results)


def test_get_school_found():
    school = data.get_school(1001)
    assert school is not None
    assert school.name == "Parramatta Public School"


def test_get_school_missing():
    assert data.get_school(99999) is None
