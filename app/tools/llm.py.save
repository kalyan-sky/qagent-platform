from sqlalchemy.orm import Session

from app.llm.gemini import GeminiLLM
from app.tools.base import BaseTool


class LLMTool(BaseTool):

    name = "llm"

    description = "General LLM."

    def __init__(self):

        self.llm = GeminiLLM()

    def execute(
        self,
        db: Session,
        prompt: str,
        history: list[str],
        memories: list[str] | None = None,
        calculator_result: str | None = None,
        **kwargs,
    ) -> dict:

        system_context = ""

        if memories:

            system_context += (
                "Relevant memories:\n"
                + "\n".join(memories)
                + "\n\n"
            )

        if calculator_result:

            system_context += (
                f"Calculator result:\n{calculator_result}\n\n"
            )

        final_prompt = ""

        if system_context:

            final_prompt += (
                "Use the following context while answering.\n\n"
            )
            final_prompt += system_context

        final_prompt += f"User: {prompt}"

        print("\nMEMORIES SENT TO LLM")

        print(memories)

        answer = self.llm.generate(
            prompt=final_prompt,
            history=history,
        )

        return {
            "response": answer,
        }
