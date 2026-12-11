# LLM API Integration Studies

Experimentos introdutórios de integração de modelos de linguagem (LLMs) com Python, realizados durante um curso da **PUC-Rio** e organizados como registro de aprendizado.

> **Escopo:** estudos de chamadas de API, prompts, temperatura e streaming. **Não se trata de um agente de IA**, sistema em produção ou aplicação com ferramentas autônomas.

## Experimentos

| Arquivo | O que demonstra |
| --- | --- |
| `examples/chamando_llm.py` | Cliente OpenAI, mensagens `system`/`user`, `temperature=0.1` e leitura da resposta de `gpt-4o-mini`. |
| `examples/teste_openai.py` | Cliente com servidor compatível com API OpenAI, modelo `meta-llama-3.1-8b-instruct`, `temperature=1.0` e `stream=True`. |

O segundo script foi adaptado para carregar URL e token do ambiente, sem divulgar o servidor utilizado no curso. Também foi acrescentado um loop para consumir os fragmentos de streaming, que não aparecia no trecho original salvo.

## Como executar

Requer Python 3.10+ e acesso válido ao serviço escolhido.

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate
pip install -r requirements.txt
```

Copie `.env.example` para `.env` e configure suas próprias credenciais **localmente**. Nunca publique o arquivo `.env`.

```bash
python examples/chamando_llm.py
python examples/teste_openai.py
```

O segundo exemplo requer um servidor compatível acessível e com o modelo especificado. O endpoint original do curso pode não estar mais disponível. Chamadas à API podem gerar custos conforme o provedor.

## Aprendizados

- Autenticação e configuração de clientes de LLM.
- Mensagens de sistema e usuário (prompting).
- Comparação de parâmetros de geração, incluindo temperatura.
- Streaming de respostas e integração com endpoints compatíveis.
- Proteção de credenciais com variáveis de ambiente.

## Estado do projeto

Repositório de **estudos e experimentos**, não validado como aplicação em produção. O funcionamento depende de credenciais e da disponibilidade dos modelos/endpoints. Os exemplos não foram testados contra as APIs nesta publicação.
