from llama_cpp import Llama

from app.core.base import BaseGenerator
from app.core.configuration import configuration
from app.core.exception import ApplicationException
from app.model.response import Response


class LlamaGenerator(BaseGenerator):

    def __init__(self):

        # load model
        self.llm = Llama(
            model_path=configuration.model_path,
            n_ctx=configuration.context_size,
            n_threads=configuration.number_of_threads,
        )

    async def generate(self, prompt: str, max_tokens: int, temperature: float) -> Response:
        """Generate text using the llama instance.
        """
        try:
           output = self.llm(
                prompt=prompt,
                max_tokens=max_tokens,
                temperature=temperature,
                stop=["</s>"],
            )
        except Exception as exception:
            print(exception)
            raise ApplicationException(message='unable to generate text using Llama LLM generator')
        return Response(output=output)

generator = LlamaGenerator()

def get_llama_generator() -> BaseGenerator:
    return generator