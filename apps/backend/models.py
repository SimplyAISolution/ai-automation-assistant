from enum import Enum
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid

class PolicyMode(str, Enum):
    strict = "strict"
    standard = "standard"
    permissive = "permissive"

class ToolName(str, Enum):
    playwright = "playwright"
    notion = "notion"
    obsidian = "obsidian"
    vscode = "vscode"
    adobe = "adobe"

class ActionSpec(BaseModel):
    action_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    tool: ToolName
    inputs: Dict[str, Any] = {}
    preconditions: List[str] = []
    outputs: Dict[str, Any] = {}
    assertions: List[str] = []

class TaskSpec(BaseModel):
    task_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    goal: str
    constraints: Dict[str, Any] = {}
    tools_allowed: List[ToolName] = [ToolName.playwright, ToolName.notion, ToolName.obsidian, ToolName.vscode]
    success_criteria: List[str] = []
    risk_level: str = "medium"
    policy_mode: PolicyMode = PolicyMode.standard
    artifacts_expected: List[str] = []

class PlanResponse(BaseModel):
    task: TaskSpec
    plan: List[ActionSpec]
    risks: List[str] = []
    required_permissions: List[str] = []

class SimulateResponse(BaseModel):
    ok: bool
    notes: List[str]
    plan: List[ActionSpec]

class ExecuteResponse(BaseModel):
    ok: bool
    results: List[Dict[str, Any]]
    assertions_passed: bool
    logs_path: str
