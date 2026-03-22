from abc import abstractmethod, ABC


class BaseGenerator(ABC):

    @abstractmethod
    async def generate(self, prompt: str, max_tokens: int, temperature: float):
        """Method to get an llm model instance"""
        pass