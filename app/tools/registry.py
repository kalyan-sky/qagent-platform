from app.tools.base import BaseTool
from app.tools.calculator import CalculatorTool
from app.tools.llm import LLMTool
from app.tools.memory import MemoryTool
from app.tools.web_search import WebSearchTool


class ToolRegistry:

    def __init__(self):

        self.tools: dict[str, BaseTool] = {}

        self.register(MemoryTool())
        self.register(CalculatorTool())
        self.register(WebSearchTool())
        self.register(LLMTool())

    def register(
        self,
        tool: BaseTool,
    ):

        self.tools[tool.name] = tool

    def get(
        self,
        name: str,
    ):

        return self.tools.get(name)

    def list_tools(
        self,
    ):

        return list(self.tools.keys())

    def descriptions(
        self,
    ) -> str:

        output = []

        for tool in self.tools.values():

            output.append(
                f"- {tool.name}: {tool.description}"
            )

        return "\n".join(output)
