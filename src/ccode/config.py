import os
import yaml
from pathlib import Path
from pydantic import BaseModel
from typing import Optional

# Search for config in current dir, or 3 levels up (project root from src/ccode/config.py)
CURRENT_DIR = Path(__file__).parent
PROJECT_ROOT = CURRENT_DIR.parent.parent
CONFIG_NAMES = ["config.yaml", "config.yml"]

class LLMConfig(BaseModel):
    provider: str = "openai"  # openai, anthropic, google, ollama
    model_name: str = "gpt-4o"
    temperature: float = 0.0
    api_key: Optional[str] = None

class SafetyConfig(BaseModel):
    confirm_writes: bool = True
    confirm_shell: bool = True

class AppConfig(BaseModel):
    llm: LLMConfig = LLMConfig()
    safety: SafetyConfig = SafetyConfig()

def get_config_path() -> Optional[Path]:
    # 1. Check current directory
    for name in CONFIG_NAMES:
        p = Path.cwd() / name
        if p.exists():
            return p
    
    # 2. Check project root (useful if running from source)
    for name in CONFIG_NAMES:
        p = PROJECT_ROOT / name
        if p.exists():
            return p
            
    return None

def load_config() -> AppConfig:
    config_path = get_config_path()
    if config_path:
        try:
            with open(config_path, "r") as f:
                data = yaml.safe_load(f) or {}
                llm_data = data.get("llm", {})
                safety_data = data.get("safety", {})
                
                return AppConfig(
                    llm=LLMConfig(**llm_data),
                    safety=SafetyConfig(**safety_data)
                )
        except Exception as e:
            print(f"Warning: Failed to parse config file: {e}")
            
    return AppConfig()
