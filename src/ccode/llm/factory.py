from langchain_core.language_models.chat_models import BaseChatModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatOllama
import os
from ..config import LLMConfig

def validate_key(config: LLMConfig, env_var: str, provider_name: str):
    """Checks if key is present in config or env."""
    key = config.api_key or os.environ.get(env_var)
    if not key:
        raise ValueError(
            f"Missing API Key for {provider_name}.\n"
            f"Please set {env_var} in your environment variables OR set 'api_key' in config.yaml."
        )
    return key

def create_llm(config: LLMConfig) -> BaseChatModel:
    """Factory to create a LangChain ChatModel based on configuration."""
    
    provider = config.provider.lower().strip()
    
    # Provider Aliases
    if provider == "gemini":
        provider = "google"
    elif provider == "claude":
        provider = "anthropic"
    elif provider == "gpt":
        provider = "openai"

    if provider == "openai":
        api_key = validate_key(config, "OPENAI_API_KEY", "OpenAI")
        return ChatOpenAI(
            model=config.model_name,
            temperature=config.temperature,
            api_key=api_key
        )
    
    elif provider == "anthropic":
        api_key = validate_key(config, "ANTHROPIC_API_KEY", "Anthropic")
        return ChatAnthropic(
            model=config.model_name,
            temperature=config.temperature,
            api_key=api_key
        )
        
    elif provider == "google":
        api_key = validate_key(config, "GOOGLE_API_KEY", "Google Gemini")
        return ChatGoogleGenerativeAI(
            model=config.model_name,
            temperature=config.temperature,
            google_api_key=api_key,
            convert_system_message_to_human=True
        )
        
    elif provider == "ollama":
        # Ollama usually doesn't need a key, but supports base_url
        return ChatOllama(
            model=config.model_name,
            temperature=config.temperature
        )
        
    else:
        raise ValueError(f"Unsupported LLM provider: {config.provider}")
