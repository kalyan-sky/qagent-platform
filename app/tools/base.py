from abc import ABC, abstractmethod
from sqlalchemy.orm import Session


class BaseTool(ABC):

    name: str
    description: str

    @abstractmethod
    def execute(
        self,
        db: Session,
        **kwargs,
    ):
        pass
