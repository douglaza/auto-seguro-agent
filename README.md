# Auto Seguro Agent

Protótipo de busca de informações sobre seguro automotivo. O projeto carrega documentos Markdown sobre assistência, coberturas, franquia e documentação de sinistro.

> **Estado atual:** `service/embeddings.py` pode gerar embeddings usando Ollama e o modelo `nomic-embed-text`. A busca em `service/rag.py` ainda usa vetores simplificados e fixos; ela não está integrada ao módulo de embeddings nem a um banco vetorial.

## Conteúdo

- `data/assistencia.md`: assistência 24 horas.
- `data/cobertura.md`: coberturas do seguro.
- `data/franquia.md`: regras gerais de franquia.
- `data/sinistro_documentos.md`: documentos para abertura de sinistro.
- `service/rag.py`: carregamento dos documentos e funções de busca.
- `service/embeddings.py`: geração de embeddings via API local do Ollama.
- `tests/test_rag.py`: testes das funções de similaridade e busca.
- `tests/test_embeddings.py`: testes do cliente de embeddings com respostas simuladas.

## Requisitos

- Python 3.9 ou superior.
- Dependências Python listadas em `requirements.txt` (`requests` e `pytest`).
- Ollama instalado e em execução apenas para gerar embeddings reais; os testes simulam a API e não precisam do serviço.

## Preparação

Na raiz do projeto, crie e ative um ambiente virtual.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Testes

Com o ambiente virtual ativado, execute:

```bash
python -m pytest
```

## Uso

Execute os módulos a partir da raiz do projeto, sempre pelo nome completo do módulo:

```bash
python3 -m service.resposta
```

Esse comando consulta o Ollama em `http://localhost:11434` usando o modelo `llama3.2`.

Para usar a função de busca em outro código:

```python
from service.rag import search

resultados = search("Como funciona a cobertura do seguro?", limiar=0.2)
for resultado in resultados:
    print(resultado["fonte"], resultado["score"])
```

Cada resultado contém a fonte, o texto do documento e a pontuação de similaridade. O parâmetro `limiar` define a pontuação mínima para incluir um resultado.

## Depuração no VS Code

Abra a raiz do projeto como workspace e selecione a configuração **Python: service.resposta** na aba Executar e Depurar. O debugger executa `service.resposta` como módulo e usa a raiz do workspace como diretório de trabalho, conforme configurado em `.vscode/launch.json`.

## Gerar embeddings com Ollama

Instale o [Ollama](https://ollama.com/) e baixe o modelo usado pelo projeto:

```bash
ollama pull nomic-embed-text
```

Certifique-se de que o serviço Ollama esteja acessível em `http://localhost:11434`. Se ele não estiver rodando como serviço, inicie-o em outro terminal:

```bash
ollama serve
```

Com o ambiente virtual ativado, gere e exiba um embedding de exemplo:

```bash
python -m service.embeddings
```

Esse módulo chama a API `/api/embed` do Ollama. A geração de embeddings ainda é independente da função `search` descrita acima.
