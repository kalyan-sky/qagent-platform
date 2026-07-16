from app.tools.web_search import WebSearchTool

tool = WebSearchTool()

result = tool.execute(
    db=None,
    query="Latest Kubernetes version",
)

print(result)
