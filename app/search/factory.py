from app.search.provider import SearchProvider


class SearchFactory:

    @staticmethod
    def create():

        return SearchProvider()
