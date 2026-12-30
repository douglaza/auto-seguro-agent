from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/embed"
MODELO_EMBEDDINGS = "nomic-embed-text"

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
cobertura = (DATA_DIR / "cobertura.md").read_text(encoding="utf-8")
franquia = (DATA_DIR / "franquia.md").read_text(encoding="utf-8")


def _gerar_embedding(texto_com_prefixo: str) -> list[float]:
    # POST para OLLAMA_URL com {"model": MODELO_EMBEDDINGS, "input": texto_com_prefixo}
    # timeout=30, raise_for_status()
    # devolver resposta.json()["embeddings"][0]
    embedding_request = {
        "model": MODELO_EMBEDDINGS,
        "input": texto_com_prefixo
    }
    response = requests.post(OLLAMA_URL, json=embedding_request, timeout=30)
    # print(response.status_code, response.text)
    response.raise_for_status()
    return response.json()["embeddings"][0]


def embed_documento(texto: str) -> list[float]:
    return _gerar_embedding(f"search_document: {texto}")


def embed_pergunta(pergunta: str) -> list[float]:
    return _gerar_embedding(f"search_query: {pergunta}")


if __name__ == "__main__":
    vetor = embed_documento(franquia)
    print(len(vetor), vetor[:5])

# print(embed_pergunta("Como funciona a cobertura do seguro?"))
# print(embed_documento(cobertura))