from math import sqrt
from pathlib import Path

# Aponta para ~/Documentos/auto-seguro-agent/data
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

assistencia = (DATA_DIR / "assistencia.md").read_text(encoding="utf-8")
cobertura = (DATA_DIR / "cobertura.md").read_text(encoding="utf-8")
franquia = (DATA_DIR / "franquia.md").read_text(encoding="utf-8")
sinistro_documentos = (DATA_DIR / "sinistro_documentos.md").read_text(
    encoding="utf-8"
)


def embed(texto: str) -> list[float]:
  # chama o modelo escolhido e devolve o vetor
  # Provisório: simula um vetor de 3 dimensões até conectar o modelo real
#   return [float(len(texto)), float(texto.count(" ")), 1.0]
  return [float(len(texto)), float(texto.count(" "))]


def cosine(a: list[float], b: list[float]) -> float:
  if len(a) != len(b):
    raise ValueError("Os vetores devem ter o mesmo tamanho")

  prod_escalar = sum(x * y for x, y in zip(a, b))
  norma_a = sqrt(sum(x**2 for x in a))
  norma_b = sqrt(sum(y**2 for y in b))

  if norma_a == 0 or norma_b == 0:
    return 0.0

  return prod_escalar / (norma_a * norma_b)


# Os vetores são calculados depois que embed() já foi definida
DOCUMENTOS = [
    ("assistencia.md", assistencia),
    ("cobertura.md", cobertura),
    ("franquia.md", franquia),
    ("sinistro_documentos.md", sinistro_documentos),
]

# BASE_VETORES = [
#     {"fonte": fonte, "texto": texto, "vetor": embed(texto)}
#     for fonte, texto in DOCUMENTOS
# ]

BASE_VETORES = [
    {"fonte": "assistencia.md", "texto": assistencia, "vetor": [0.7, 0.7]},
    {"fonte": "cobertura.md", "texto": cobertura, "vetor": [0, 1]},
    {"fonte": "franquia.md", "texto": franquia, "vetor": [1, 0]},
    {"fonte": "sinistro_documentos.md", "texto": sinistro_documentos, "vetor": [0.6, 0.4]}
]

def search_by_vector(vetor_pergunta: list[float], indice: list[dict], limiar: float = 0.3) -> list[dict]:
  resultados = []
  for item in indice:
    score = cosine(vetor_pergunta, item["vetor"])
    if score >= limiar:
      resultados.append(
          {"fonte": item["fonte"], "texto": item["texto"], "score": score}
      )

  return sorted(resultados, key=lambda x: x["score"], reverse=True)


def search(pergunta: str, limiar: float = 0.3) -> list[dict]:
  vetor_pergunta = embed(pergunta)

  return search_by_vector(vetor_pergunta, BASE_VETORES, limiar)



if __name__ == "__main__":
  print(search("Como funciona a cobertura do seguro?", limiar=0.2))

print(cosine([1, 0], [0.6, 0.4]))
# print(search("Como funciona a cobertura do seguro?", limiar=0.2))