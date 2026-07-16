from google import genai

from app.config.settings import settings


class EmbeddingService:

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.gemini_api_key,
        )

    def embed(
        self,
        text: str,
    ) -> list[float]:

        response = self.client.models.embed_content(
            model=settings.gemini_embedding_model,
            contents=text,
        )

        return response.embeddings[0].values
