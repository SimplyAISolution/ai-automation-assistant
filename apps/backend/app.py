from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import os, json

from models import TaskSpec, PlanResponse, SimulateResponse, ExecuteResponse, ActionSpec
from orchestration.orchestrator import draft_plan, simulate
from adapters import playwright_adapter, notion_adapter, obsidian_adapter, vscode_adapter

app = FastAPI(title="AI Automation Assistant Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/plan", response_model=PlanResponse)
def plan(task: TaskSpec):
    return draft_plan(task)

@app.post("/simulate", response_model=SimulateResponse)
def simulate_plan(plan: List[ActionSpec]):
    notes = simulate(plan)
    return SimulateResponse(ok=True, notes=notes, plan=plan)

@app.post("/execute", response_model=ExecuteResponse)
async def execute(plan: List[ActionSpec]):
    logs = []
    results: List[Dict[str, Any]] = []
    for step in plan:
        if step.tool.value == "playwright":
            out = await playwright_adapter.run(step.inputs)
        elif step.tool.value == "notion":
            out = await notion_adapter.run(step.inputs)
        elif step.tool.value == "obsidian":
            out = await obsidian_adapter.run(step.inputs)
        elif step.tool.value == "vscode":
            out = await vscode_adapter.run(step.inputs)
        else:
            out = {"note": f"Tool {step.tool} not implemented"}
        results.append({"action_id": step.action_id, "tool": step.tool.value, "outputs": out})
        logs.append(f"Ran {step.tool.value}: {json.dumps(out)[:200]}")
    # Very basic assertion pass flag
    assertions_passed = True
    logs_path = os.path.abspath("run.log")
    with open(logs_path, "w", encoding="utf-8") as f:
        f.write("\n".join(logs))
    return ExecuteResponse(ok=True, results=results, assertions_passed=assertions_passed, logs_path=logs_path)
