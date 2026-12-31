# Auto Seguro Agent

Protótipo de busca de informações e triagem de mensagens sobre seguro automotivo. O projeto carrega documentos Markdown sobre assistência, coberturas, franquia e documentação de sinistro.

> **Estado atual:** `service/rag.py` gera embeddings dos documentos e das perguntas usando Ollama e o modelo `nomic-embed-text`, e classifica os resultados por similaridade de cosseno. Os embeddings dos documentos são mantidos em memória durante a execução; não há integração com um banco vetorial. `service/triagem.py` classifica mensagens em categorias definidas e valida a resposta JSON com Pydantic, solicitando correção por até três tentativas.

## Conteúdo

- `data/assistencia.md`: assistência 24 horas.
- `data/cobertura.md`: coberturas do seguro.
- `data/franquia.md`: regras gerais de franquia.
- `data/sinistro_documentos.md`: documentos para abertura de sinistro.
- `service/rag.py`: carregamento dos documentos e funções de busca.
- `service/embeddings.py`: geração de embeddings via API local do Ollama.
- `service/triagem.py`: classificação de mensagens e validação do resultado.
- `tests/test_rag.py`: testes das funções de similaridade e busca.
- `tests/test_embeddings.py`: testes do cliente de embeddings com respostas simuladas.
- `tests/test_triagem.py`: testes da validação e das tentativas de correção da triagem.
- `scripts/avaliacao_triagem.py`: avaliação manual da classificação em mensagens rotuladas.

## Requisitos

- Python 3.10 ou superior.
- Dependências Python listadas em `requirements.txt` (`requests`, `pydantic`, `pytest` e `pytest-cov`).
- Ollama instalado e em execução para gerar embeddings e respostas reais. Os testes simulam as chamadas e não precisam do serviço.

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

Para classificar uma mensagem de suporte:

```python
from service.triagem import triar_mensagem

triagem = triar_mensagem("Bati meu carro e preciso abrir um sinistro.")
print(triagem.intencao.value)
print(triagem.model_dump())
```

O resultado validado contém intenção, urgência, placa (quando informada), dados faltantes, indicação de encaminhamento humano e resumo. Se a resposta do modelo continuar inválida após três tentativas, `triar_mensagem` levanta `TriagemInvalidaError`, com a última resposta, o erro de validação e a quantidade de tentativas.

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

Com o ambiente virtual ativado, é possível gerar e exibir um embedding de exemplo:

```bash
python -m service.embeddings
```

Esse módulo chama a API `/api/embed` do Ollama. A função `search` usa essas funções de embedding para comparar a pergunta com os documentos do corpus.
