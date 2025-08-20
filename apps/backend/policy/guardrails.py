from typing import List
from .models import ToolName, TaskSpec

def validate_tools_allowed(task: TaskSpec) -> List[str]:
    problems = []
    if not task.tools_allowed:
        problems.append("No tools allowed; cannot execute any actions.")
    return problems

def allowed_to_use(tool: ToolName, task: TaskSpec) -> bool:
    return tool in task.tools_allowed
