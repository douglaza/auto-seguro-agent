from pydantic import ValidationError

from service.triagem import TriagemMensagem

dados_validos = {
    "intencao": "sinistro",  # ou Intencao.SINISTRO
    "urgencia": "alta",  # ou Urgencia.ALTA
    "placa_veiculo": "ABC1D23",
    "dados_faltantes": ["boletim_ocorrencia"],
    "requer_humano": False,
    "resumo": "Cliente relatou colisão traseira e precisa abrir sinistro.",
}

# Forma 1: recomendada no Pydantic v2 para dicionários
triagem = TriagemMensagem.model_validate(dados_validos)


print(triagem.intencao)  # Intencao.SINISTRO
print(triagem.intencao.value)  # 'sinistro'


dados_invalidos = {
    "intencao": "cancelamento",  # Não existe em Intencao
    "urgencia": "media",
    "placa_veiculo": None,
    "dados_faltantes": [],
    "requer_humano": True,
    "resumo": "Cliente quer cancelar a apólice.",
}


try:
  TriagemMensagem.model_validate(dados_invalidos)
except ValidationError as erro:
  print("Falha na validação!")
  print(erro)