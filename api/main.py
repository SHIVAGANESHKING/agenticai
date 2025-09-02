from fastapi import FastAPI
from pydantic import BaseModel
from agents.personnel_agent import run_agent

app = FastAPI()

class Query(BaseModel):
    query: str

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/agent")
def run_personnel_agent(query: Query):
    """
    Runs the personnel agent with the given query.
    """
    return run_agent(query.query)
