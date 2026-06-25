from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Literal, Optional

from app.vibes import filter_cases_by_vibe, get_all_vibes, normalize_vibe
from app.cases import get_case_by_id, load_cases, with_display_title, with_display_titles
from app.matcher import find_matches
from app.external_sources import merge_cases, search_openlibrary_cases
from scripts.import_openlibrary import add_case, build_case_from_work, fetch_work_by_title

SourceMode = Literal["local", "external", "all"]

app = FastAPI(
    title="Sherlock Story Finder API",
    version="0.1.0",
)


class MatchRequest(BaseModel):
    query: str


class ImportRequest(BaseModel):
    title: str


@app.get("/")
def root():
    return {"message": "Sherlock Story Finder API is running"}


@app.get("/cases")
def get_cases():
    cases = load_cases()

    return {
        "count": len(cases),
        "cases": with_display_titles(cases),
    }

@app.get("/cases/{case_id}")
def get_case(case_id: str):
    case = get_case_by_id(case_id)

    if case is None:
        raise HTTPException(status_code=404, detail="Case not found")

    return with_display_title(case)

@app.post("/match")
def match_case(
    request: MatchRequest,
    limit: int = Query(default=3, ge=1, le=10),
    source: SourceMode = Query(default="local"),
    vibe: Optional[str] = Query(default=None),
    include_external: Optional[bool] = Query(default=None, deprecated=True),
    use_cache: bool = Query(default=True),
):
    local_cases = load_cases()
    external_cases = []

    # Backward compatibility:
    # old /match?include_external=true works like source=all
    if include_external is True and source == "local":
        source = "all"

    if source in ["external", "all"]:
        external_cases = search_openlibrary_cases(
            request.query,
            limit=10,
            use_cache=use_cache,
        )

    if source == "local":
        cases = local_cases
    elif source == "external":
        cases = external_cases
    else:
        cases = merge_cases(local_cases, external_cases)

    selected_vibe = None

    if vibe:
        selected_vibe = normalize_vibe(vibe)
        cases = filter_cases_by_vibe(cases, selected_vibe)

    matches = find_matches(request.query, cases, limit=limit)

    return {
        "query": request.query,
        "limit": limit,
        "source": source,
        "vibe": selected_vibe,
        "include_external": source in ["external", "all"],
        "use_cache": use_cache,
        "local_count": len(local_cases),
        "external_count": len(external_cases),
        "matches": matches,
    }

@app.post("/import/openlibrary")
def import_openlibrary_case(request: ImportRequest):
    work = fetch_work_by_title(request.title)

    if work is None:
        return {
            "imported": False,
            "message": "No work found or request failed.",
            "title": request.title,
        }

    case = build_case_from_work(work)
    added = add_case(case)

    if not added:
        return {
            "imported": False,
            "message": "Case already exists.",
            "case": case,
        }

    return {
        "imported": True,
        "message": "Case imported successfully.",
        "case": case,
    }

@app.get("/vibes")
def get_vibes():
    cases = load_cases()
    vibes = get_all_vibes(cases)

    return {
        "count": len(vibes),
        "vibes": vibes,
    }