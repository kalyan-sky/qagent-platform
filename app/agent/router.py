from app.tools.registry import ToolRegistry


class AgentRouter:

    @staticmethod
    def route(
        query: str,
    ) -> str:

        q = query.lower()

        if any(word in q for word in [
            "my name",
            "who am i",
            "where do i live",
            "what do you know",
            "remember",
            "preference",
            "about me",
        ]):
            return "memory"

        if any(op in q for op in [
            "+",
            "-",
            "*",
            "/",
        ]):
            return "calculator"

        return "llm"
