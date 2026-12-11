"""Experimento introdutório: chamada de um LLM via API OpenAI.

Adaptado de um exercício realizado em curso da PUC-Rio.
Requer OPENAI_API_KEY no arquivo .env ou no ambiente.
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.1,
    messages=[
        {
            "role": "system",
            "content": "Você é um expert em recrutamento de TI.",
        },
        {
            "role": "user",
            "content": "Escreva dicas de como ter um perfil atrativo para estágio em dados.",
        },
    ],
)

print(completion.choices[0].message.content)
