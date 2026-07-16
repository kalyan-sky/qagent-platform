import json

from app.llm.embeddings import EmbeddingService
from app.llm.gemini import GeminiLLM
from app.repositories.memory_repository import MemoryRepository


class MemoryExtractor:

    llm = GeminiLLM()
    embedding = EmbeddingService()

    @classmethod
    def extract(
        cls,
        prompt: str,
        response: str,
    ) -> list[str]:

        extraction_prompt = f"""
Extract ONLY long-term user facts.

Examples:

My name is John.
I work at Google.
I live in Singapore.
My favourite language is Python.

Ignore:
- greetings
- temporary requests
- calculations
- explanations

Return JSON.

Example:

[
  "User's name is John",
  "User works at Google"
]

Conversation

User:
{prompt}

Assistant:
{response}
"""

        result = cls.llm.generate(extraction_prompt)

        try:
            return json.loads(result)
        except Exception:
            return []
