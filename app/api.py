from fastapi import FastAPI
from pydantic import BaseModel

from app.cases import load_cases
from app.matcher import find_matches


app = FastAPI(
    title="Sherlock Story Finder API",
    version="0.1.0",
)


class MatchRequest(BaseModel):
    query: str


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