from app.search.factory import SearchFactory

provider = SearchFactory.create()

results = provider.search(
    "Latest Kubernetes version",
)

for result in results:

    print("=" * 60)
    print(result.title)
    print(result.url)
    print(result.content)
