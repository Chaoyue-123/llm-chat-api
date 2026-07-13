from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    
    app_name: str = "LLM Chat API"
    app_env: str = "dev"

    llm_provider: str = "deepseek"
    deepseek_api_key: str
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
   

    openai_api_key: str = ""
    openai_model: str = "gpt-5.5"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8",extra="ignore",)

settings = Settings()