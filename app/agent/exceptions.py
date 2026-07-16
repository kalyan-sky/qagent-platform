class AgentException(Exception):
    pass


class MaxStepsExceeded(AgentException):
    pass


class MaxToolCallsExceeded(AgentException):
    pass


class MaxLLMCallsExceeded(AgentException):
    pass
