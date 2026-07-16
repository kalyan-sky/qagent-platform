from google import genai

from app.config.settings import settings
from app.llm.base import BaseLLM


class GeminiLLM(BaseLLM):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.gemini_api_key,
        )
        self.model = settings.gemini_model

    def generate(
        self,
        prompt: str,
        history: list[str] | None = None,
        memories: list[str] | None = None,
    ) -> str:
        """
        Generate a response using Gemini with
        conversation history and retrieved memories.
        """

        conversation = ""

        if history:
            conversation += "### Conversation History ###\n"

            for message in history:
                conversation += f"{message}\n"

        if memories:
            conversation += "\n### Relevant Memories ###\n"

            for memory in memories:
                conversation += f"- {memory}\n"

        conversation += f"""

### Current User Message ###
{prompt}

### Instructions ###
- Use the relevant memories whenever they help answer the user's question.
- If the memories are unrelated, ignore them.
- Answer naturally.
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=conversation,
        )

        if (
            response is None
            or response.text is None
            or response.text.strip() == ""
        ):
            return "I couldn't generate a response."

        return response.text.strip()
