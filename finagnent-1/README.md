# finagnent-1 - DeepSeek Integration

Module d'integration DeepSeek pour le projet GENESIS-REVENUE-OS.

## Installation

```bash
cd finagnent-1
pip install -r requirements.txt
```

## Configuration

1. Copiez le fichier `.env.example` vers `.env` a la racine du projet :

```bash
copy ..\.env.example ..\.env
```

2. Editez le fichier `.env` et ajoutez votre cle API DeepSeek :

```
DEEPSEEK_API_KEY=votre-cle-api-ici
```

## Utilisation

### Test de connexion

```bash
cd finagnent-1
python deepseek_client.py
```

### Dans votre code Python

```python
from finagnent_1.deepseek_client import chat

# Simple question
response = chat("Bonjour, comment ca va?")
print(response)

# Conversation avec historique
from finagnent_1.deepseek_client import chat_with_history

messages = [
    {"role": "system", "content": "Tu es un assistant utile."},
    {"role": "user", "content": "Quelle est la capitale de la France?"}
]
response = chat_with_history(messages)
print(response)
```

## Modeles disponibles

- `deepseek-chat` - Modele de conversation (defaut)
- `deepseek-coder` - Modele specialise pour le code
