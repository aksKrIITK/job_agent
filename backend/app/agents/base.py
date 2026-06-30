from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """
    Base class for all Agents in the JobAgent system.
    """
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def run(self, *args, **kwargs):
        pass
