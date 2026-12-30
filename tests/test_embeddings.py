import pytest
import requests

from service import embeddings


class RespostaFalsa:
    def __init__(self, corpo):
        self.corpo = corpo

    def raise_for_status(self):
        pass

    def json(self):
        return self.corpo


def test_embed_documento_usa_prefixo_de_documento(monkeypatch):
    chamadas = []

    def post_falso(url, json, timeout):
        chamadas.append({"url": url, "json": json, "timeout": timeout})
        return RespostaFalsa({"embeddings": [[0.1, 0.2, 0.3]]})

    monkeypatch.setattr(embeddings.requests, "post", post_falso)

    vetor = embeddings.embed_documento("texto da franquia")

    assert vetor == [0.1, 0.2, 0.3]
    assert chamadas[0]["json"] == {
        "model": "nomic-embed-text",
        "input": "search_document: texto da franquia",
    }
    assert chamadas[0]["timeout"] == 30

def test_embed_pergunta_usa_prefixo_de_pergunta(monkeypatch):
    chamadas = []

    def post_falso(url, json, timeout):
        chamadas.append({"url": url, "json": json, "timeout": timeout})
        return RespostaFalsa({"embeddings": [[0.4, 0.5, 0.6]]})

    monkeypatch.setattr(embeddings.requests, "post", post_falso)

    vetor = embeddings.embed_pergunta("Como funciona a cobertura do seguro?")

    assert vetor == [0.4, 0.5, 0.6]
    assert chamadas[0]["json"] == {
        "model": "nomic-embed-text",
        "input": "search_query: Como funciona a cobertura do seguro?",
    }
    assert chamadas[0]["timeout"] == 30

def test_embed_documento_levanta_excecao_se_post_falha(monkeypatch):
    def post_falso(url, json, timeout):
        raise requests.exceptions.RequestException("Falha na requisição")

    monkeypatch.setattr(embeddings.requests, "post", post_falso)

    with pytest.raises(requests.exceptions.RequestException):
        embeddings.embed_documento("texto da franquia")