from app.llm.gemini import GeminiLLM

llm = GeminiLLM()


def generate_title(message: str) -> str:
    prompt = f"""
Generate a short conversation title.

Rules:
- Maximum 5 words
- No quotes
- No punctuation at the end
- Return ONLY the title

User message:
{message}
"""

    try:
        title = llm.generate(prompt=prompt).strip()

        if not title:
            return "New Conversation"

        return title

    except Exception:
        return "New Conversation"
