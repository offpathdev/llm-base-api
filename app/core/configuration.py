from dotenv import load_dotenv
from pydantic.v1 import BaseSettings

load_dotenv()

class Configuration(BaseSettings):

    # application configuration
    app_name: str = "llm-base-api"
    debug: bool = False

    # LLM configuration
    model_path: str = "app/data/llama/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
    context_size: int | None = 512
    number_of_threads: int | None = 4

configuration = Configuration()