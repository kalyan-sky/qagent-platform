from dataclasses import dataclass


@dataclass
class Observation:

    tool: str

    success: bool

    output: str
