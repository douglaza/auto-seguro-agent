from pathlib import Path

from service.embeddings import embed_documento, embed_pergunta
from service.rag import cosine

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
cobertura = (DATA_DIR / "cobertura.md").read_text(encoding="utf-8")
franquia = (DATA_DIR / "franquia.md").read_text(encoding="utf-8")
assistencia = (DATA_DIR / "assistencia.md").read_text(encoding="utf-8")
sinistro_documentos = (DATA_DIR / "sinistro_documentos.md").read_text(encoding="utf-8")

PERGUNTAS_TESTE = [
    "Minha franquia é cobrada em perda total?",
    "Guincho está incluído?",
    "Quais documentos preciso após uma batida com terceiro?",
    "Acessório não declarado está coberto?",
    "Vocês cobrem enchente na minha rua?",
    "Se o carro der perda total, pago franquia?"
]

documentos_brutos = [
    ("cobertura.md", cobertura),
    ("franquia.md", franquia),
    ("assistencia.md", assistencia),
    ("sinistro_documentos.md", sinistro_documentos),
]

documentos_indexados = []
for fonte, texto in documentos_brutos:
    documentos_indexados.append({
        "fonte": fonte,
        "texto": texto,
        "vetor": embed_documento(texto),
    })

# for documento in documentos_indexados:
#     print(documento["fonte"], len(documento["vetor"]))

for pergunta in PERGUNTAS_TESTE:
    vetor_pergunta = embed_pergunta(pergunta)
    resultados = []
    for documento in documentos_indexados:
        score = cosine(vetor_pergunta, documento["vetor"])
        resultados.append({"fonte": documento["fonte"], "score": score})
    resultados.sort(key=lambda x: x["score"], reverse=True)
    print(f"  {pergunta}")
    for resultado in resultados:
        print(f"    {resultado['fonte']}: {resultado['score']:.3f}")