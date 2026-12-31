"""Recupera evidências do corpus de seguro auto por similaridade semântica.

Os embeddings são gerados via Ollama local; a geração da resposta fica em
service.resposta.
"""

from math import sqrt
from pathlib import Path

from service.embeddings import embed_documento, embed_pergunta

LIMIAR_PADRAO = 0.67

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

assistencia = (DATA_DIR / "assistencia.md").read_text(encoding="utf-8")
cobertura = (DATA_DIR / "cobertura.md").read_text(encoding="utf-8")
franquia = (DATA_DIR / "franquia.md").read_text(encoding="utf-8")
sinistro_documentos = (DATA_DIR / "sinistro_documentos.md").read_text(
    encoding="utf-8"
)

_documentos_indexados: list[dict] | None = None

def _obter_documentos_indexados() -> list[dict]:
    global _documentos_indexados
    if _documentos_indexados is None:
        _documentos_indexados = [
            {
                "fonte": fonte,
                "texto": texto,
                "vetor": embed_documento(texto),
            }
            for fonte, texto in DOCUMENTOS
        ]
    return _documentos_indexados


def cosine(a: list[float], b: list[float]) -> float:
  if len(a) != len(b):
    raise ValueError("Os vetores devem ter o mesmo tamanho")

  prod_escalar = sum(x * y for x, y in zip(a, b))
  norma_a = sqrt(sum(x**2 for x in a))
  norma_b = sqrt(sum(y**2 for y in b))

  if norma_a == 0 or norma_b == 0:
    return 0.0

  return prod_escalar / (norma_a * norma_b)


DOCUMENTOS = [
    ("assistencia.md", assistencia),
    ("cobertura.md", cobertura),
    ("franquia.md", franquia),
    ("sinistro_documentos.md", sinistro_documentos),
]

def search_by_vector(vetor_pergunta: list[float], documentos_indexados: list[dict], limiar: float = 0.3) -> list[dict]:
  resultados = []
  for item in documentos_indexados:
    score = cosine(vetor_pergunta, item["vetor"])
    if score >= limiar:
      resultados.append(
          {"fonte": item["fonte"], "texto": item["texto"], "score": score}
      )

  return sorted(resultados, key=lambda x: x["score"], reverse=True)


def search(pergunta: str, limiar: float = LIMIAR_PADRAO) -> list[dict]:
  """Retorna evidências com score >= limiar, ordenadas do maior para o menor.

  Lista vazia indica que nenhum documento atingiu o limiar; quem chama deve
  tratar isso como evidência insuficiente. O limiar depende do modelo de
  embeddings e deve ser reavaliado se ele mudar.
  """
  vetor_pergunta = embed_pergunta(pergunta)

  return search_by_vector(vetor_pergunta, _obter_documentos_indexados(), limiar)


# if __name__ == "__main__":
#     for pergunta in [
#         "Minha franquia é cobrada em perda total?",
#         "Guincho está incluído?",
#         "Quais documentos preciso após uma batida com terceiro?",
#         "Acessório não declarado está coberto?",
#         "Vocês cobrem enchente na minha rua?",
#         "Se o carro der perda total, pago franquia?"
#     ]:
#         print(f"  {pergunta}")
#         for resultado in search(pergunta):
#             print(f"    {resultado['fonte']}: {resultado['score']:.3f}")