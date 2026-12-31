"""Produz respostas a partir das evidências recuperadas pelo módulo service.rag."""

import requests

from service.rag import search

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
MODELO_GERACAO = "llama3.2"

RESPOSTA_SEM_EVIDENCIA = (
    "Não encontrei essa informação na base. "
    "Pode reformular a pergunta ou dar mais contexto?"
)


def _chamar_llm(prompt: str) -> str:
    response = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": MODELO_GERACAO,
            "stream": False,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0},
        },
        timeout=120
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def responder(pergunta: str) -> dict:
    """Responde com base nas evidências; sem evidências, não chama o LLM."""
    evidencias = search(pergunta)
    if not evidencias:
        return {"resposta": RESPOSTA_SEM_EVIDENCIA, "fontes": []}

    trechos = "\n\n".join(
        f"[{evidencia['fonte']}] {evidencia['texto']}" for evidencia in evidencias
    )
    
    prompt = (
        "Responda à pergunta usando somente os trechos abaixo, "
        "de forma direta e curta.\n"
        "Se o trecho afirmar uma negação sobre o tema da pergunta, "
        "transmita essa negação na resposta; isso não é ausência de informação.\n"
        "Só diga 'Não encontrei' se nenhum trecho mencionar o tema da pergunta.\n"
        "Termine citando a fonte entre colchetes, usando o nome que aparece antes do trecho..\n\n"
        f"{trechos}\n\nPergunta: {pergunta}"
    )

    return {
        "resposta": _chamar_llm(prompt),
        "fontes": [evidencia["fonte"] for evidencia in evidencias],
        "score": [f"{evidencia['score']:.3f}" for evidencia in evidencias],
    }

if __name__ == "__main__":
    for pergunta in [
        "Minha franquia é cobrada em perda total?",
        "Guincho está incluído?",
        "Quais documentos preciso após uma batida com terceiro?",
        "Acessório não declarado está coberto?",
        "Vocês cobrem enchente na minha rua?",
        "Se o carro der perda total, pago franquia?"
    ]:
        print(f"Pergunta: {pergunta}")
        resposta = responder(pergunta)
        print(f"Resposta: {resposta['resposta']}")
        print(f"Fontes: {resposta['fontes']}")
        print(f"Score: {resposta.get('score', 'N/A')}\n")