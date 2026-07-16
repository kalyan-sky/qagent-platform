from ddgs import DDGS

from app.search.base import BaseSearchProvider
from app.search.models import SearchResult


class SearchProvider(BaseSearchProvider):

    def search(
        self,
        query: str,
        max_results: int = 5,
    ) -> list[SearchResult]:

        results = []

        with DDGS() as ddgs:

            response = ddgs.text(
                query,
                max_results=max_results,
            )

            for item in response:

                results.append(
                    SearchResult(
                        title=item.get("title", ""),
                        url=item.get("href", ""),
                        content=item.get("body", ""),
                    )
                )

        return results
