from app.agent.models import ExecutionPlan, PlanStep
from app.services.query_classifier import QueryClassifier


class PlanningService:

    @staticmethod
    def create_plan(
        prompt: str,
    ) -> ExecutionPlan:

        if QueryClassifier.needs_memory(prompt):
            return ExecutionPlan(
                steps=[
                    PlanStep(
                        tool="memory",
                        arguments={
                            "query": prompt,
                        },
                        reasoning="Retrieve relevant memories.",
                    )
                ]
            )

        return ExecutionPlan(
            steps=[
                PlanStep(
                    tool="llm",
                    arguments={
                        "prompt": prompt,
                    },
                    reasoning="General LLM response.",
                )
            ]
        )
