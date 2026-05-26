from fastapi import FastAPI
from agent import Agent28
app = FastAPI(title="Multi-Source-Customer-360")
agent = Agent28()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
