from app.search.factory import SearchFactory


class WebSearchService:

    provider = SearchFactory.create()

    @classmethod
    def search(
        cls,
        query: str,
        max_results: int = 5,
    ) -> list[str]:

        results = cls.provider.search(
            query=query,
            max_results=max_results,
        )

        return [
            f"""
Title: {result.title}

URL: {result.url}

Content:
{result.content}
""".strip()
            for result in results
        ]
