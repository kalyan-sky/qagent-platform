from sqlalchemy.orm import Session

from app.tools.base import BaseTool


class WebSearchTool(BaseTool):

    name = "web"

    description = "Search the internet."

    def execute(
        self,
        db: Session,
        query: str,
        **kwargs,
    ):

        # Placeholder
        # Later we'll replace this with Tavily/Serper/Google Search

        return {
            "response": f"[WEB SEARCH RESULT]\nSearch requested for: {query}"
        }
