from langchain_google_genai import ChatGoogleGenerativeAI
from src.config.settings import settings

def get_llm():
    """Initializes and returns the LLM client based on the current environment."""
    print(f"Loading LLM with model: {settings.current_llm_model} for environment: {settings.app_env}")
    llm = ChatGoogleGenerativeAI(
        model=settings.current_llm_model,
        google_api_key=settings.google_api_key,
        max_tokens=300 
    )
    return llm