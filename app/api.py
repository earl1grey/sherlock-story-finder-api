from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

from app.cases import get_case_by_id, load_cases, with_display_title, with_display_titles
from app.matcher import find_matches
from app.external_sources import merge_cases, search_openlibrary_cases
from scripts.import_openlibrary import add_case, build_case_from_work, fetch_work_by_title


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
    include_external: bool = Query(default=False),
    use_cache: bool = Query(default=True),
):
    local_cases = load_cases()
    external_cases = []

    cases = local_cases

    if include_external:
        external_cases = search_openlibrary_cases(
            request.query,
            limit=10,
            use_cache=use_cache,
        )
        cases = merge_cases(local_cases, external_cases)

    matches = find_matches(request.query, cases, limit=limit)

    return {
        "query": request.query,
        "limit": limit,
        "include_external": include_external,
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