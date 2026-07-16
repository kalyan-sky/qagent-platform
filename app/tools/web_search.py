from sqlalchemy.orm import Session

from app.services.web_search_service import WebSearchService
from app.tools.base import BaseTool


class WebSearchTool(BaseTool):

    name = "web_search"

    description = "Search the web for recent information."

    def execute(
        self,
        db: Session,
        query: str,
        **kwargs,
    ) -> dict:

        results = WebSearchService.search(
            query=query,
        )

        return {
            "search_results": results,
        }
