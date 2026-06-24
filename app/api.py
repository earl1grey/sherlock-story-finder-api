from fastapi import FastAPI
from pydantic import BaseModel

from app.cases import load_cases
from app.matcher import find_matches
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
        "cases": cases,
    }


@app.post("/match")
def match_case(request: MatchRequest):
    cases = load_cases()
    matches = find_matches(request.query, cases)

    return {
        "query": request.query,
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