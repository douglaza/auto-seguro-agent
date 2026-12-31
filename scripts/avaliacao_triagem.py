from service.triagem import Intencao, TriagemInvalidaError, triar_mensagem

CASOS_ROTULADOS = [
    ("Bati meu carro agora na avenida, placa ABC1D23. Para-choque caiu.", Intencao.SINISTRO),
    ("Um terceiro bateu na traseira do meu carro ontem. Como abro o processo?", Intencao.SINISTRO),
    ("Meu carro não liga e estou na rua. Preciso de guincho.", Intencao.ASSISTENCIA),
    ("O pneu furou na estrada. Vocês mandam alguém trocar?", Intencao.ASSISTENCIA),
    ("Acessório instalado depois da contratação está coberto?", Intencao.COBERTURA),
    ("Meu seguro cobre enchente e queda de árvore?", Intencao.COBERTURA),
    ("Qual é o valor da franquia para arrumar a porta?", Intencao.FRANQUIA),
    ("Em perda total eu pago franquia?", Intencao.FRANQUIA),
    ("Quero cancelar minha apólice hoje mesmo, como faço?", Intencao.OUTRO),
    ("Preciso trocar o endereço de cobrança do meu contrato.", Intencao.OUTRO),
]

acertos = 0
for mensagem, intencao_esperada in CASOS_ROTULADOS:
    try:
        triagem = triar_mensagem(mensagem)
    except TriagemInvalidaError as erro:
        print(f"ERRO  esperado={intencao_esperada.value}  {mensagem}")
        print(f"      última resposta do modelo: {erro.ultima_resposta}")
        print(f"      erro de validação: {erro.erro_validacao}")
        continue
    except Exception as erro:
        print(f"ERRO  esperado={intencao_esperada.value}  {type(erro).__name__}: {mensagem}")
        continue
    acertou = triagem.intencao == intencao_esperada
    acertos += acertou
    marca = "OK   " if acertou else "FALHA"
    print(f"{marca} esperado={intencao_esperada.value} obtido={triagem.intencao.value}  {mensagem}")

print(f"\nAcertos: {acertos}/{len(CASOS_ROTULADOS)}")