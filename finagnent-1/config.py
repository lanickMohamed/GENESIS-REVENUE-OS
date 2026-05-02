"""Configuration loader for DeepSeek integration."""

import os
from pathlib import Path

try:
    from dotenv import load_dotenv

    env_path = Path(__file__).parent.parent / ".env"
    load_dotenv(env_path)
except ImportError:
    pass


def get_api_key() -> str:
    """Get DeepSeek API key from environment."""
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError(
            "DEEPSEEK_API_KEY not found. "
            "Create a .env file with: DEEPSEEK_API_KEY=your-key-here"
        )
    return api_key


def get_base_url() -> str:
    """Get DeepSeek base URL."""
    return os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
