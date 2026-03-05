from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import run_agent

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Cyber Agent running"}


class Query(BaseModel):
    question: str


@app.post("/query")
def query_api(q: Query):

    answer, logs = run_agent(q.question)

    return {
        "answer": answer,
        "logs": logs
    }