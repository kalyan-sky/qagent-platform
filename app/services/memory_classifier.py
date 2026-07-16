from app.llm.gemini import GeminiLLM


class MemoryClassifier:

    llm = GeminiLLM()

    @classmethod
    def should_store(
        cls,
        message: str,
    ) -> bool:

        prompt = f"""
You are a memory classifier.

Determine whether the following user message contains
long-term personal information that should be remembered.

Remember things like:
- Name
- Age
- Job
- Skills
- Preferences
- Goals
- Location
- Family
- Education
- Experience
- Personal projects

Do NOT remember:
- Greetings
- Small talk
- General questions
- Temporary requests
- One-time tasks
- Generic knowledge questions

Reply ONLY with:

YES

or

NO

Message:
{message}
"""

        response = cls.llm.generate(prompt).strip().upper()

        return response.startswith("YES")
