import requests

from service.triagem import triar_mensagem

mensagens_teste = [
    # 1. Acidente com placa (esperado: intencao="sinistro", urgencia="alta", placa preenchida)
    "Bati meu carro agora na avenida, placa ABC1D23. Não houve feridos, mas o para-choque caiu.",

    # 2. Dúvida sobre franquia sem placa (esperado: intencao="franquia", urgencia="baixa", placa=None)
    "Qual é o valor da franquia caso eu precise acionar o seguro para arrumar a porta?",

    # 3. Fora do escopo - cancelamento (esperado: intencao="outro", requer_humano=True)
    "Quero cancelar minha apólice de seguro hoje mesmo, como faço?",
]

for i, msg in enumerate(mensagens_teste, start=1):
    print(f"\n--- Teste {i} ---")
    print(f"Entrada: {msg}")
    try:
        resultado = triar_mensagem(msg)
        print("Objeto validado:", repr(resultado))
    except requests.exceptions.Timeout as erro:
        print(f"Falha de timeout ({type(erro).__name__}): {erro}")
    except Exception as erro:
        print(f"Outra falha ({type(erro).__name__}): {erro}")