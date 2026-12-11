"""Experimento com API compatível com OpenAI e modelo Llama.

Adaptado de um exercício realizado em curso da PUC-Rio.
A URL do servidor e a credencial são configuradas no .env.
O experimento original ativava stream=True, mas não consumia a saída;
o loop final foi acrescentado para demonstrar o streaming.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

base_url = os.getenv("LLM_BASE_URL")
api_key = os.getenv("LLM_API_KEY")
if not base_url or not api_key:
    raise RuntimeError("Defina LLM_BASE_URL e LLM_API_KEY no .env antes de executar.")

print("Iniciando o cliente compatível com OpenAI...")
client = OpenAI(base_url=base_url, api_key=api_key)
print("Cliente iniciado.")

completion = client.chat.completions.create(
    model="meta-llama-3.1-8b-instruct",
    messages=[
        {
            "role": "system",
            "content": "Você é um expert sobre a história dos LLMs.",
        },
        {
            "role": "user",
            "content": "Em um parágrafo, conte uma história do primeiro LLM.",
        },
    ],
    temperature=1.0,
    stream=True,
)

for chunk in completion:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
print()
