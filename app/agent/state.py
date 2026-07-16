from dataclasses import dataclass, field


@dataclass(slots=True)
class AgentState:

    current_step: int = 0

    llm_calls: int = 0

    tool_calls: int = 0

    retries: int = 0

    reflection_count: int = 0

    observations: list[str] = field(default_factory=list)
