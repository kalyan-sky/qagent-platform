import json
import re

from app.agent.models import ExecutionPlan, PlanStep
from app.agent.planning_prompt import PLANNER_PROMPT
from app.llm.gemini import GeminiLLM


class LLMPlanner:

    def __init__(self):
        self.llm = GeminiLLM()

    @staticmethod
    def extract_expression(
        prompt: str,
    ) -> str:

        matches = re.findall(
            r"[0-9\.\+\-\*\/\(\)\%\s]+",
            prompt,
        )

        expression = "".join(matches).strip()

        return expression

    def create_plan(
        self,
        prompt: str,
    ) -> ExecutionPlan:

        planner_prompt = PLANNER_PROMPT.replace(
            "<<PROMPT>>",
            prompt,
        )

        response = self.llm.generate(
            prompt=planner_prompt,
        )

        response = (
            response.replace("```json", "")
            .replace("```", "")
            .strip()
        )

        print("\n===== PLANNER RAW OUTPUT =====")
        print(response)
        print("==============================\n")

        try:

            data = json.loads(response)

            steps: list[PlanStep] = []

            for item in data["steps"]:

                tool = item["tool"]

                arguments = {}

                if tool == "memory":

                    arguments["query"] = prompt

                elif tool == "calculator":

                    arguments["expression"] = self.extract_expression(
                        prompt
                    )

                else:

                    arguments["prompt"] = prompt

                steps.append(
                    PlanStep(
                        tool=tool,
                        arguments=arguments,
                        reasoning=item["reasoning"],
                    )
                )

            # --------------------------------------------------
            # Auto append LLM after Memory
            # --------------------------------------------------

            if (
                len(steps) == 1
                and steps[0].tool == "memory"
            ):

                steps.append(
                    PlanStep(
                        tool="llm",
                        arguments={
                            "prompt": prompt,
                        },
                        reasoning="Answer using retrieved memories.",
                    )
                )

            # --------------------------------------------------
            # Auto append LLM after Calculator
            # --------------------------------------------------

            if (
                len(steps) == 1
                and steps[0].tool == "calculator"
            ):

                steps.append(
                    PlanStep(
                        tool="llm",
                        arguments={
                            "prompt": prompt,
                        },
                        reasoning="Explain calculation naturally.",
                    )
                )

            print("\n===== FINAL PLAN =====")

            for i, step in enumerate(
                steps,
                start=1,
            ):

                print(f"Step {i}")
                print(f"Tool      : {step.tool}")
                print(f"Reasoning : {step.reasoning}")
                print()

            print("======================\n")

            return ExecutionPlan(
                steps=steps,
            )

        except Exception as e:

            print("\n===== PLANNER ERROR =====")
            print(e)
            print(response)
            print("=========================\n")

            return ExecutionPlan(
                steps=[
                    PlanStep(
                        tool="llm",
                        arguments={
                            "prompt": prompt,
                        },
                        reasoning="Planner fallback.",
                    )
                ]
            )
