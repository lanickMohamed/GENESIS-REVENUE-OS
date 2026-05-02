"""DeepSeek API client for finagnent-1 project."""

from openai import OpenAI
from config import get_api_key, get_base_url


def create_client() -> OpenAI:
    """Create DeepSeek client using OpenAI-compatible API."""
    return OpenAI(
        api_key=get_api_key(),
        base_url=get_base_url(),
    )


def chat(message: str, model: str = "deepseek-chat") -> str:
    """Send a message to DeepSeek and get a response."""
    client = create_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": message}
        ],
    )

    return response.choices[0].message.content


def chat_with_history(messages: list, model: str = "deepseek-chat") -> str:
    """Send conversation history to DeepSeek."""
    client = create_client()

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    print("Testing DeepSeek connection...")
    try:
        response = chat("Bonjour! Dis-moi simplement 'connexion reussie'")
        print(f"Response: {response}")
    except Exception as e:
        print(f"Error: {e}")
