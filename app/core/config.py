from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class OllamaSettings(BaseModel):
    BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "qwen3:14b"
    EMBEDDING_MODEL: str = "bge-m3"


class ChromaSettings(BaseModel):
    PERSIST_DIR: str = "./chroma_data"
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200


class AppSettings(BaseModel):
    UPLOAD_DIR: str = "./uploads"


class Settings(BaseSettings):
    app: AppSettings = AppSettings()
    ollama: OllamaSettings = OllamaSettings()
    chroma: ChromaSettings = ChromaSettings()

    model_config = SettingsConfigDict(env_file=".env", env_nested_delimiter="__")


settings = Settings()
