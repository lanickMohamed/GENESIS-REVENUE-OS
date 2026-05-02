"""
DeepSeek Client - finagnent-1
Client pour interagir avec l'API DeepSeek
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client():
    """Crée et retourne un client DeepSeek."""
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError(
            "DEEPSEEK_API_KEY non trouvée. "
            "Créez un fichier .env avec votre clé API."
        )

    return OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )


def chat(message: str, model: str = "deepseek-chat") -> str:
    """
    Envoie un message à DeepSeek et retourne la réponse.

    Args:
        message: Le message à envoyer
        model: Le modèle à utiliser (deepseek-chat ou deepseek-coder)

    Returns:
        La réponse de DeepSeek
    """
    client = get_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "Vous êtes un assistant utile."},
            {"role": "user", "content": message}
        ],
        stream=False
    )

    return response.choices[0].message.content


def chat_code(message: str) -> str:
    """Utilise le modèle deepseek-coder pour les questions de code."""
    return chat(message, model="deepseek-coder")


if __name__ == "__main__":
    print("Test de connexion à DeepSeek...")
    try:
        response = chat("Dis 'Connexion réussie!' en une phrase.")
        print(f"Réponse: {response}")
        print("\nConnexion DeepSeek OK!")
    except Exception as e:
        print(f"Erreur: {e}")
