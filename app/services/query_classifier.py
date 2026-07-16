from app.llm.gemini import GeminiLLM


class QueryClassifier:

    llm = GeminiLLM()

    @classmethod
    def needs_memory(
        cls,
        query: str,
    ) -> bool:

        prompt = f"""
You are a classifier.

Determine whether answering the user's question requires
retrieving previously stored long-term memory.

Reply ONLY with YES or NO.

Question:
{query}
"""

        response = cls.llm.generate(prompt).strip().upper()

        return response.startswith("YES")

    @classmethod
    def classify(
        cls,
        query: str,
    ) -> str:

        prompt = f"""
You are a routing classifier.

Choose exactly ONE tool.

Available tools:

memory
calculator
llm

Rules:

- Use memory if the user asks about previously stored personal information.
- Use calculator if the user asks for calculations or arithmetic.
- Otherwise use llm.

Reply with ONLY one word:

memory
calculator
llm

Question:
{query}
"""

        response = (
            cls.llm.generate(prompt)
            .strip()
            .lower()
        )

        if "memory" in response:
            return "memory"

        if "calculator" in response:
            return "calculator"

        return "llm"
