"""Gera embeddings pela API local do Ollama usando o modelo nomic-embed-text.

Usa ``search_document`` para textos indexados e ``search_query`` para perguntas,
distinguindo as tarefas conforme esperado pelo modelo.
"""

from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/embed"
MODELO_EMBEDDINGS = "nomic-embed-text"

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
cobertura = (DATA_DIR / "cobertura.md").read_text(encoding="utf-8")
franquia = (DATA_DIR / "franquia.md").read_text(encoding="utf-8")


def _gerar_embedding(texto_com_prefixo: str) -> list[float]:
    embedding_request = {
        "model": MODELO_EMBEDDINGS,
        "input": texto_com_prefixo
    }
    response = requests.post(OLLAMA_URL, json=embedding_request, timeout=30)
    response.raise_for_status()
    return response.json()["embeddings"][0]


def embed_documento(texto: str) -> list[float]:
    return _gerar_embedding(f"search_document: {texto}")


def embed_pergunta(pergunta: str) -> list[float]:
    return _gerar_embedding(f"search_query: {pergunta}")


# if __name__ == "__main__":
#     vetor = embed_documento(franquia)
#     print(len(vetor), vetor[:5])