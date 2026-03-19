from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    openrouter_api_key: str = Field(..., env="OPENROUTER_API_KEY")
    openrouter_model: str = Field(default="google/gemini-2.5-flash-lite-preview-09-2025", env="LLM_MODEL")
    debug: bool = Field(default=True, env="DEBUG")
    bot_token: str = Field(..., env="BOT_TOKEN")
    faiss_index_path: str = Field(default="./data/faiss_index", env="FAISS_INDEX_PATH")
    embeddings_model: str = Field(default="paraphrase-multilingual-MiniLM-L12-v2", env="EMBEDDINGS_MODEL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()