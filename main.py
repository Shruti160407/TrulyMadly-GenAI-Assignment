from fastapi import FastAPI
from pydantic import BaseModel
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

app = FastAPI()

class TaskRequest(BaseModel):
    task: str

@app.post("/run")
def run_task(request: TaskRequest):
    plan = planner_agent(request.task)
    results = executor_agent(plan)
    final = verifier_agent(results)
    return final
