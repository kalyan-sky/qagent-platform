from sqlalchemy.orm import Session

from app.tools.base import BaseTool


class CalculatorTool(BaseTool):

    name = "calculator"

    description = "Evaluate mathematical expressions."

    def execute(
        self,
        db: Session,
        expression: str,
        **kwargs,
    ) -> str:

        answer = eval(expression)

        return f"The answer is {answer}."
