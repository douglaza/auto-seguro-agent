# Auto Seguro Agent

Protótipo de busca de informações sobre seguro automotivo. O projeto carrega documentos Markdown sobre assistência, coberturas, franquia e documentação de sinistro, e oferece funções para consultar esses conteúdos por similaridade de cosseno.

> **Estado atual:** a função `embed` e os vetores da base são simplificados e provisórios. O projeto ainda não usa um modelo real de embeddings nem um banco vetorial.

## Conteúdo

- `data/assistencia.md`: assistência 24 horas.
- `data/cobertura.md`: coberturas do seguro.
- `data/franquia.md`: regras gerais de franquia.
- `data/sinistro_documentos.md`: documentos para abertura de sinistro.
- `service/rag.py`: carregamento dos documentos e funções de busca.
- `tests/test_rag.py`: testes das funções de similaridade e busca.

## Requisitos

- Python 3.9 ou superior.
- `pytest` para executar os testes.

## Preparação

Na raiz do projeto, crie e ative um ambiente virtual.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

Windows (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pytest
```

## Testes

Com o ambiente virtual ativado, execute:

```bash
python -m pytest
```

## Uso

Da raiz do projeto, importe `search` para pesquisar nos documentos:

```python
from service.rag import search

resultados = search("Como funciona a cobertura do seguro?", limiar=0.2)
for resultado in resultados:
    print(resultado["fonte"], resultado["score"])
```

Cada resultado contém a fonte, o texto do documento e a pontuação de similaridade. O parâmetro `limiar` define a pontuação mínima para incluir um resultado.
