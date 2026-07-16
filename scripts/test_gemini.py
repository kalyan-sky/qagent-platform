from app.llm.gemini import GeminiLLM

llm = GeminiLLM()

response = llm.generate(
    "Reply with exactly: Gemini connection successful."
)

print(response)
