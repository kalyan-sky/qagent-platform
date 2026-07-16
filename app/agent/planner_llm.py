import json
import re

from app.agent.models import ExecutionPlan, PlanStep
from app.agent.planning_prompt import PLANNER_PROMPT
from app.llm.gemini import GeminiLLM


class LLMPlanner:

    def __init__(self):
        self.llm = GeminiLLM()

    @staticmethod
    def extract_expression(prompt: str) -> str:

        matches = re.findall(
            r"[0-9\.\+\-\*\/\(\)\%\s]+",
            prompt,
        )

        return "".join(matches).strip()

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

        try:

            data = json.loads(response)

            steps = []

            for item in data["steps"]:

                tool = item["tool"]

                arguments = {}

                if tool == "memory":

                    arguments["query"] = prompt

                elif tool == "calculator":

                    arguments["expression"] = self.extract_expression(prompt)

                elif tool == "web_search":

                    arguments["query"] = prompt

                else:

                    arguments["prompt"] = prompt

                steps.append(
                    PlanStep(
                        tool=tool,
                        arguments=arguments,
                        reasoning=item["reasoning"],
                    )
                )

            return ExecutionPlan(
                steps=steps,
            )

        except Exception as e:

            print(e)
            print(response)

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
