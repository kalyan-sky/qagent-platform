from sqlalchemy.orm import Session

from app.agent.config import AgentConfig
from app.agent.executor import Executor
from app.agent.models import ExecutionPlan
from app.agent.observation import Observation
from app.agent.reasoning import Reasoner
from app.agent.state import AgentState


class AgentRuntime:

    def __init__(self):

        self.executor = Executor()
        self.reasoner = Reasoner()
        self.config = AgentConfig()

    def run(
        self,
        db: Session,
        conversation_id: int,
        history: list[str],
        plan: ExecutionPlan,
    ):

        state = AgentState()

        context = {}

        final_response = ""

        print("\n========== RUNTIME ==========")

        for index, step in enumerate(
            plan.steps,
            start=1,
        ):

            if state.current_step >= self.config.max_steps:
                break

            result = self.executor.execute(
                db=db,
                conversation_id=conversation_id,
                history=history,
                step=step,
                state=state,
                config=self.config,
                context=context,
            )

            context.update(result)

            if "response" in result:
                final_response = result["response"]

            observation = Observation(
                tool=step.tool,
                success=True,
                output=result,
            )

            print(observation.output)

            if not self.reasoner.should_continue(observation):
                pass

        return final_response
