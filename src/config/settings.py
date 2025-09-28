from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    # Your API key loaded from .env
    google_api_key: str

    # Define the models for each environment
    gemini_model_trial: str
    gemini_model_prod: str

    # Use a Literal to ensure the environment value is either 'trial' or 'prod'
    app_env: Literal["trial", "prod"] = "trial"

    class Config:
        env_file = ".myenv"

    @property
    def current_llm_model(self) -> str:
        """Returns the appropriate LLM model name based on the APP_ENV."""
        if self.app_env == "prod":
            return self.gemini_model_prod
        return self.gemini_model_trial

# Create a singleton instance of the settings
settings = Settings()