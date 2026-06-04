"""In-memory dataset of NSW schools (illustrative sample).

The query functions work identically against the full data.NSW schools master
dataset — only the data source would change (e.g. read from a database).
"""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class School:
    code: int
    name: str
    suburb: str
    sector: str        # Government / Catholic / Independent
    level: str         # Primary / Secondary / Combined
    enrolments: int
    latitude: float
    longitude: float

    def to_dict(self) -> dict:
        return asdict(self)


SCHOOLS: list[School] = [
    School(1001, "Parramatta Public School", "Parramatta", "Government", "Primary", 620, -33.8150, 151.0011),
    School(1002, "Sydney Secondary College", "Sydney", "Government", "Secondary", 1180, -33.8688, 151.2093),
    School(1003, "Liverpool Boys High School", "Liverpool", "Government", "Secondary", 740, -33.9203, 150.9237),
    School(1004, "Newcastle Grammar School", "Newcastle", "Independent", "Combined", 950, -32.9283, 151.7817),
    School(1005, "Wollongong Public School", "Wollongong", "Government", "Primary", 410, -34.4248, 150.8931),
    School(1006, "Penrith Catholic College", "Penrith", "Catholic", "Secondary", 880, -33.7510, 150.6940),
    School(1007, "Blacktown West Public School", "Blacktown", "Government", "Primary", 530, -33.7711, 150.9057),
    School(1008, "Campbelltown Performing Arts HS", "Campbelltown", "Government", "Secondary", 1020, -34.065, 150.8142),
    School(1009, "Hornsby Girls High School", "Hornsby", "Government", "Secondary", 690, -33.7048, 151.0993),
    School(1010, "Manly Village Public School", "Manly", "Government", "Primary", 480, -33.7969, 151.2840),
    School(1011, "Chatswood High School", "Chatswood", "Government", "Secondary", 1240, -33.7969, 151.1803),
    School(1012, "St Mary's Catholic Primary", "Bankstown", "Catholic", "Primary", 360, -33.9171, 151.0349),
    School(1013, "Dubbo College", "Dubbo", "Government", "Combined", 1450, -32.2569, 148.6011),
    School(1014, "Coffs Harbour Christian School", "Coffs Harbour", "Independent", "Combined", 720, -30.2963, 153.1157),
    School(1015, "Wagga Wagga High School", "Wagga Wagga", "Government", "Secondary", 810, -35.1082, 147.3598),
]


def search_schools(
    *,
    query: str = "",
    sector: str = "",
    level: str = "",
) -> list[School]:
    """Filter schools by free-text (name/suburb), sector, and level."""
    results = SCHOOLS
    q = query.strip().lower()
    if q:
        results = [s for s in results if q in s.name.lower() or q in s.suburb.lower()]
    if sector:
        results = [s for s in results if s.sector == sector]
    if level:
        results = [s for s in results if s.level == level]
    return results


def get_school(code: int) -> School | None:
    return next((s for s in SCHOOLS if s.code == code), None)


def all_sectors() -> list[str]:
    return sorted({s.sector for s in SCHOOLS})


def all_levels() -> list[str]:
    return sorted({s.level for s in SCHOOLS})
