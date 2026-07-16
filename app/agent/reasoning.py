from app.agent.observation import Observation


class Reasoner:

    def should_continue(
        self,
        observation: Observation,
    ) -> bool:

        # Phase 1:
        # Execute planner steps exactly once.
        # No autonomous replanning yet.

        return False
