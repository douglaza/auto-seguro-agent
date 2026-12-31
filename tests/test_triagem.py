import pytest

from service.triagem import (
    Intencao,
    TriagemInvalidaError,
    TriagemMensagem,
    Urgencia,
    triar_mensagem,
)

JSON_VALIDO = (
    '{"intencao":"sinistro","urgencia":"alta","placa_veiculo":"ABC1D23",'
    '"dados_faltantes":[],"requer_humano":false,"resumo":"Colisão com dano."}'
)
JSON_INTENCAO_INVALIDA = (
    '{"intencao":"inventada","urgencia":"alta","placa_veiculo":"ABC1D23",'
    '"dados_faltantes":[],"requer_humano":false,"resumo":"Colisão com dano."}'
)


def test_triar_mensagem_corrige_resposta_invalida_na_segunda_chamada(monkeypatch):
    respostas = iter([JSON_INTENCAO_INVALIDA, JSON_VALIDO])
    prompts = []

    def chamar_llm_falso(prompt):
        prompts.append(prompt)
        return next(respostas)

    monkeypatch.setattr("service.triagem._chamar_llm", chamar_llm_falso)

    resultado = triar_mensagem("Bati meu carro.")

    assert resultado.intencao == Intencao.SINISTRO
    assert resultado.urgencia == Urgencia.ALTA
    assert len(prompts) == 2
    assert "inventada" in prompts[1]
    assert "intencao" in prompts[1]
    assert "Erro de validação" in prompts[1]


def test_triar_mensagem_levanta_erro_apos_tres_chamadas(monkeypatch):
    chamadas = []

    def chamar_llm_falso(prompt):
        chamadas.append(prompt)
        return JSON_INTENCAO_INVALIDA

    monkeypatch.setattr("service.triagem._chamar_llm", chamar_llm_falso)

    with pytest.raises(TriagemInvalidaError) as erro:
        triar_mensagem("Bati meu carro.")

    assert len(chamadas) == 3
    assert erro.value.tentativas == 3
    assert erro.value.ultima_resposta == JSON_INTENCAO_INVALIDA


def test_triar_mensagem_valida_de_primeira_nao_pede_correcao(monkeypatch):
    prompts = []

    def chamar_llm_falso(prompt):
        prompts.append(prompt)
        return JSON_VALIDO

    monkeypatch.setattr("service.triagem._chamar_llm", chamar_llm_falso)

    resultado = triar_mensagem("Bati meu carro.")

    assert isinstance(resultado, TriagemMensagem)
    assert len(prompts) == 1
    assert "Sua resposta anterior foi rejeitada" not in prompts[0]
