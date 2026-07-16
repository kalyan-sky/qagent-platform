from sqlalchemy.orm import Session

from app.agent.config import AgentConfig
from app.agent.planner_llm import LLMPlanner
#from app.agent.planner import Planner
from app.agent.runtime import AgentRuntime
from app.services.reflection_service import ReflectionService


class Agent:

    def __init__(self):

        self.config = AgentConfig()
        self.planner = LLMPlanner()
        #self.planner = Planner()
        self.runtime = AgentRuntime()

    def run(
        self,
        db: Session,
        conversation_id: int,
        prompt: str,
        history: list[str],
    ) -> str:

        response = ""

        reflection_count = 0

        while reflection_count < self.config.max_reflections:

            plan = self.planner.create_plan(
                prompt=prompt,
            )

            print("\n========== AGENT ==========")
            print(f"Prompt : {prompt}")

            for index, step in enumerate(
                plan.steps,
                start=1,
            ):
                print(f"\nStep {index}")
                print(f"Tool      : {step.tool}")
                print(f"Reasoning : {step.reasoning}")

            print("===========================\n")

            response = self.runtime.run(
                db=db,
                conversation_id=conversation_id,
                history=history,
                plan=plan,
            )

            if not ReflectionService.should_retry(
                prompt=prompt,
                response=response,
            ):
                break

            reflection_count += 1

            print(
                f"\nReflection {reflection_count}: retrying...\n"
            )

        print("\n======= AGENT SUMMARY =======")
        print(f"Reflections : {reflection_count}")
        print("=============================\n")

        return response
