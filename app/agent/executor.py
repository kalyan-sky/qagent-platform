from sqlalchemy.orm import Session

from app.agent.config import AgentConfig
from app.agent.exceptions import (
    MaxLLMCallsExceeded,
    MaxToolCallsExceeded,
)
from app.agent.models import PlanStep
from app.agent.state import AgentState
from app.tools.registry import ToolRegistry


class Executor:

    def __init__(self):
        self.registry = ToolRegistry()

    def execute(
        self,
        db: Session,
        conversation_id: int,
        history: list[str],
        step: PlanStep,
        state: AgentState,
        config: AgentConfig,
        context: dict,
    ) -> dict:

        state.current_step += 1

        tool = step.tool

        selected_tool = self.registry.get(tool)

        if selected_tool is None:
            raise ValueError(f"Unknown tool: {tool}")

        state.tool_calls += 1

        if state.tool_calls > config.max_tool_calls:
            raise MaxToolCallsExceeded()

        # -------------------------
        # MEMORY
        # -------------------------

        if tool == "memory":

            return selected_tool.execute(
                db=db,
                conversation_id=conversation_id,
                query=step.arguments["query"],
            )

        # -------------------------
        # WEB SEARCH
        # -------------------------

        if tool == "web_search":

            return selected_tool.execute(
                db=db,
                query=step.arguments["query"],
            )

        # -------------------------
        # CALCULATOR
        # -------------------------

        if tool == "calculator":

            expression = (
                step.arguments["expression"]
                .replace(" ", "")
                .replace("=", "")
            )

            return selected_tool.execute(
                db=db,
                expression=expression,
            )

        # -------------------------
        # LLM
        # -------------------------

        state.llm_calls += 1

        if state.llm_calls > config.max_llm_calls:
            raise MaxLLMCallsExceeded()

        return selected_tool.execute(
            db=db,
            prompt=step.arguments["prompt"],
            history=history,
            memories=context.get("memories"),
            calculator_result=context.get("response"),
            search_results=context.get("search_results"),
        )
