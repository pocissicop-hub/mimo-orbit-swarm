from dataclasses import dataclass
from typing import List, Dict


@dataclass
class Agent:
    name: str
    role: str
    focus: str

    def run(self, task: str) -> Dict[str, str]:
        return {
            "agent": self.name,
            "role": self.role,
            "task": task,
            "output": self._draft(task),
        }

    def _draft(self, task: str) -> str:
        if self.name == "Planner":
            return (
                "Break the task into discovery, implementation, verification, "
                "and reporting phases. Identify missing credentials and infra assumptions."
            )
        if self.name == "Coder":
            return (
                "Create minimal scripts, config templates, and reproducible examples. "
                "Prefer small composable modules over large monoliths."
            )
        if self.name == "Debugger":
            return (
                "Collect logs, isolate reproduction steps, rank root causes, "
                "and verify fixes with command-level checks."
            )
        if self.name == "DevOps":
            return (
                "Estimate CPU, RAM, disk, ports, services, backup needs, "
                "and operational risks before deployment."
            )
        if self.name == "Reviewer":
            return (
                "Score completeness, correctness, safety, maintainability, "
                "and whether the result is actionable for a builder."
            )
        return "Analyze the task and produce a concise actionable result."


def default_agents() -> List[Agent]:
    return [
        Agent("Planner", "task decomposition", "milestones and dependencies"),
        Agent("Coder", "implementation", "scripts and integrations"),
        Agent("Debugger", "root cause analysis", "logs and failures"),
        Agent("DevOps", "deployment planning", "VPS and production readiness"),
        Agent("Reviewer", "quality review", "risks and final scoring"),
    ]
