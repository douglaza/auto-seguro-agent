from service.resposta import RESPOSTA_SEM_EVIDENCIA, responder


def test_responder_sem_evidencia(monkeypatch):
    monkeypatch.setattr("service.resposta.search", lambda pergunta: [])

    def chamar_llm_falso(prompt):
        raise AssertionError("Não deveria chamar o LLM quando não há evidência")

    monkeypatch.setattr("service.resposta._chamar_llm", chamar_llm_falso)

    resultado = responder("Pergunta sem evidência")
    assert resultado["resposta"] == RESPOSTA_SEM_EVIDENCIA
    assert resultado["fontes"] == []

def test_responder_com_evidencia(monkeypatch):
    def search_falso(pergunta):
        return [
            {"fonte": "assistencia.md", "texto": "Trecho de assistência", "score": 0.8},
            {"fonte": "cobertura.md", "texto": "Trecho de cobertura", "score": 0.75},
        ]

    monkeypatch.setattr("service.resposta.search", search_falso)

    prompt_capturados = []

    def chamar_llm_falso(prompt):
        prompt_capturados.append(prompt)
        return "Resposta gerada pelo LLM"

    monkeypatch.setattr("service.resposta._chamar_llm", chamar_llm_falso)

    resultado = responder("Pergunta com evidência")
    assert resultado["resposta"] == "Resposta gerada pelo LLM"
    assert resultado["fontes"] == ["assistencia.md", "cobertura.md"]
    assert resultado["score"] == ["0.800", "0.750"]
    assert "Trecho de assistência" in prompt_capturados[0]
    assert "[assistencia.md]" in prompt_capturados[0]
    assert "Pergunta com evidência" in prompt_capturados[0]