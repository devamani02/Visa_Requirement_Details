from fastapi import FastAPI
from pydantic import BaseModel
from backend.graph import build_graph

app = FastAPI()
graph = build_graph()

class VisaRequest(BaseModel):
    passport: str
    destination: str
    purpose: str = "tourist"

@app.post("/visa")
def get_visa(req: VisaRequest):
    state = {
        "passport": req.passport,
        "destination": req.destination,
        "purpose": req.purpose
    }

    result = graph.invoke(state)

    return {"result": result["response"]}