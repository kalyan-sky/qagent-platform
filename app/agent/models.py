from dataclasses import dataclass, field


@dataclass(slots=True)
class PlanStep:

    tool: str

    arguments: dict = field(default_factory=dict)

    reasoning: str = ""


@dataclass(slots=True)
class ExecutionPlan:

    steps: list[PlanStep]
