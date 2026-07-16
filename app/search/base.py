from abc import ABC, abstractmethod

from app.search.models import SearchResult


class BaseSearchProvider(ABC):

    @abstractmethod
    def search(
        self,
        query: str,
        max_results: int = 5,
    ) -> list[SearchResult]:
        pass
