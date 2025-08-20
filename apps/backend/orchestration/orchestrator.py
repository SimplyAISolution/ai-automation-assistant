from typing import List, Dict, Any
from .models import TaskSpec, ActionSpec, ToolName, PlanResponse
from .policy.guardrails import validate_tools_allowed, allowed_to_use

def draft_plan(task: TaskSpec) -> PlanResponse:
    problems = validate_tools_allowed(task)
    plan: List[ActionSpec] = []

    goal_lower = task.goal.lower()

    # Heuristic step suggestions
    if "notion" in goal_lower and allowed_to_use(ToolName.notion, task):
        plan.append(ActionSpec(
            tool=ToolName.notion,
            inputs={"op": "create_page", "title": "Project Brief", "properties": {"Status": "Draft"}},
            assertions=["outputs.page_url is not None"]
        ))

    if ("obsidian" in goal_lower or "note" in goal_lower) and allowed_to_use(ToolName.obsidian, task):
        plan.append(ActionSpec(
            tool=ToolName.obsidian,
            inputs={"op": "write_note", "path": "Research/Brief.md", "content": "# Brief\n\nTBD"},
            assertions=["file_exists('Research/Brief.md')"]
        ))

    if ("browser" in goal_lower or "web" in goal_lower or "research" in goal_lower) and allowed_to_use(ToolName.playwright, task):
        plan.append(ActionSpec(
            tool=ToolName.playwright,
            inputs={"op": "visit_and_extract", "url": "https://example.com", "selector": "h1"},
            assertions=["len(outputs.text) > 0"]
        ))

    if "repo" in goal_lower and allowed_to_use(ToolName.vscode, task):
        plan.append(ActionSpec(
            tool=ToolName.vscode,
            inputs={"op": "scaffold_repo", "name": "example-repo"},
            assertions=["dir_exists('example-repo')"]
        ))

    if not plan:
        # Fallback minimal plan
        if allowed_to_use(ToolName.obsidian, task):
            plan.append(ActionSpec(
                tool=ToolName.obsidian,
                inputs={"op": "write_note", "path": "Tasks/Plan.md", "content": f"# Plan for: {task.goal}\n\n- [ ] TODO"},
                assertions=["file_exists('Tasks/Plan.md')"]
            ))

    required_permissions = [f"tool:{a.tool}" for a in plan]
    return PlanResponse(task=task, plan=plan, risks=problems, required_permissions=required_permissions)

def simulate(plan: List[ActionSpec]) -> List[str]:
    notes = []
    for step in plan:
        notes.append(f"Would run {step.tool} with inputs {step.inputs}")
    return notes
