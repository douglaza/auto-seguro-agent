from service.rag import (
    assistencia,
    cobertura,
    cosine,
    franquia,
    search,
    search_by_vector,
    sinistro_documentos,
)

BASE_VETORES = [
    {"fonte": "assistencia.md", "texto": assistencia, "vetor": [0.7, 0.7]},
    {"fonte": "cobertura.md", "texto": cobertura, "vetor": [0, 1]},
    {"fonte": "franquia.md", "texto": franquia, "vetor": [1, 0]},
    {"fonte": "sinistro_documentos.md", "texto": sinistro_documentos, "vetor": [0.6, 0.4]}
]

def test_cosine():
    assert cosine([1, 0], [0, 1]) == 0.0
    assert cosine([1, 1], [1, -1]) == 0.0
    assert cosine([2, 0], [1, 0]) == 1.0
    assert cosine ([1,0], [1,0]) == 1.0


# def test_search():
#     pergunta = "Como funciona a cobertura do seguro?"
#     assert [item["fonte"] for item in search(pergunta, limiar=0.3)] == ["franquia.md", "sinistro_documentos.md", "assistencia.md"]
#     assert [item["fonte"] for item in search(pergunta, limiar=0.8)] == ["franquia.md", "sinistro_documentos.md"]


def test_search_by_vector():
    vetor_pergunta = [1,0]
    assert [item["fonte"] for item in search_by_vector(vetor_pergunta, BASE_VETORES, limiar=0.3)] == ["franquia.md", "sinistro_documentos.md", "assistencia.md"]
    assert [item["fonte"] for item in search_by_vector(vetor_pergunta, BASE_VETORES, limiar=0.8)] == ["franquia.md", "sinistro_documentos.md"]
    assert [item["fonte"] for item in search_by_vector([0, -1], BASE_VETORES, limiar=0.1)] == []