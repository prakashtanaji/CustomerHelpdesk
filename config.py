from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llm_provider: str = "anthropic"  # "anthropic" | "ollama"

    anthropic_api_key: str | None = None
    anthropic_model: str = "claude-sonnet-5"

    ollama_model: str = "llama3.2"
    ollama_base_url: str = "http://localhost:11434"

    langchain_tracing_v2: bool = False
    langchain_api_key: str | None = None
    langchain_project: str = "customer-helpdesk"

    app_host: str = "0.0.0.0"
    app_port: int = 8000
    log_level: str = "INFO"
    trace_log_path: str = "logs/trace.log"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
