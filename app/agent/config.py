from dataclasses import dataclass


@dataclass(slots=True)
class AgentConfig:

    # Maximum planning/execution steps
    max_steps: int = 5

    # Maximum tool invocations
    max_tool_calls: int = 5

    # Maximum Gemini calls
    max_llm_calls: int = 3

    # Retry count per tool
    max_retries: int = 1

    # Maximum execution time
    timeout_seconds: int = 20

    # Maximum memories injected
    max_memories: int = 5

    # Minimum similarity score
    similarity_threshold: float = 0.70


    #maximum reflection
    max_reflections: int = 1
