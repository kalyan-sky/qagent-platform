import re

from app.agent.models import ExecutionPlan, PlanStep
from app.services.query_classifier import QueryClassifier


class Planner:

    @staticmethod
    def extract_expression(prompt: str) -> str:
        """
        Extract a mathematical expression from natural language.
        """

        match = re.findall(r"[0-9\.\+\-\*\/\(\)\%\s]+", prompt)

        expression = "".join(match).strip()

        return expression

    def create_plan(
        self,
        prompt: str,
    ) -> ExecutionPlan:

        tool = QueryClassifier.classify(prompt)

        steps: list[PlanStep] = []

        if tool == "memory":

            steps.append(
                PlanStep(
                    tool="memory",
                    arguments={
                        "query": prompt,
                    },
                    reasoning="Retrieve relevant memories.",
                )
            )

            steps.append(
                PlanStep(
                    tool="llm",
                    arguments={
                        "prompt": prompt,
                    },
                    reasoning="Generate final response.",
                )
            )

            return ExecutionPlan(steps=steps)

        if tool == "calculator":

            expression = self.extract_expression(prompt)

            steps.append(
                PlanStep(
                    tool="calculator",
                    arguments={
                        "expression": expression,
                    },
                    reasoning="Evaluate mathematical expression.",
                )
            )

            return ExecutionPlan(steps=steps)

        steps.append(
            PlanStep(
                tool="llm",
                arguments={
                    "prompt": prompt,
                },
                reasoning="General conversation.",
            )
        )

        return ExecutionPlan(steps=steps)
