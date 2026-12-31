import json
from enum import Enum

from pydantic import BaseModel, ConfigDict, ValidationError

from service.resposta import _chamar_llm


class Intencao(str, Enum):
    SINISTRO = "sinistro"
    ASSISTENCIA = "assistencia"
    COBERTURA = "cobertura"
    FRANQUIA = "franquia"
    OUTRO = "outro"


class Urgencia(str, Enum):
    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"


class TriagemMensagem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    intencao: Intencao
    urgencia: Urgencia
    placa_veiculo: str | None
    dados_faltantes: list[str]
    requer_humano: bool
    resumo: str


class TriagemInvalidaError(Exception):
    """Modelo não produziu triagem válida dentro do teto de tentativas."""

    def __init__(self, ultima_resposta: str, erro_validacao: ValidationError, tentativas: int):
        super().__init__(
            f"Triagem inválida após {tentativas} tentativas: {erro_validacao}"
        )
        self.ultima_resposta = ultima_resposta
        self.erro_validacao = erro_validacao
        self.tentativas = tentativas


def _montar_prompt_triagem(mensagem: str) -> str:
    return (
        "Classifique a mensagem de suporte abaixo em uma intenção:\n"
        "- sinistro: relata um evento que já aconteceu (batida, roubo, dano) "
        "ou quer abrir/acompanhar o processo do sinistro.\n"
        "- assistencia: pede ajuda imediata na rua (guincho, pneu, bateria, chaveiro). "
        "Não é pedido administrativo.\n"
        "- cobertura: pergunta se algo está ou não coberto pelo seguro. "
        "Se a pergunta é sobre valor ou cobrança de franquia, não é cobertura.\n"
        "- franquia: pergunta sobre valor, cobrança ou pagamento da franquia, "
        "inclusive em perda total.\n"
        "- outro: qualquer pedido que não se encaixe acima, como cancelar a apólice, "
        "trocar endereço, boleto ou dados do contrato.\n\n"
        "Responda somente com JSON, sem texto antes ou depois, neste formato:\n"        
        "Classifique a mensagem de suporte abaixo e responda somente com JSON, "
        "sem texto antes ou depois, neste formato:\n"
        '{"intencao": "sinistro|assistencia|cobertura|franquia|outro", '
        '"urgencia": "baixa|media|alta", '
        '"placa_veiculo": a placa somente se a mensagem a informar; '
        'se não informar, use null. Nunca invente placa.\n'
        '"dados_faltantes": lista de dados necessários que a mensagem não traz; '
        'se não falta nada, use [] (lista vazia), nunca null.\n'
        '"requer_humano": true ou false, '
        '"resumo": "uma frase"}\n\n'
        f"Mensagem: {mensagem}"
    )


def triar_mensagem(mensagem: str, max_tentativas: int = 3) -> TriagemMensagem:
    prompt = _montar_prompt_triagem(mensagem)
    ultimo_erro: ValidationError | None = None

    for tentativa in range(1, max_tentativas + 1):
        texto_resposta = _chamar_llm(prompt)
        try:
            return TriagemMensagem.model_validate_json(texto_resposta)
        except ValidationError as erro:
            ultimo_erro = erro
            prompt = (
                f"{_montar_prompt_triagem(mensagem)}\n\n"
                f"Sua resposta anterior foi rejeitada: {texto_resposta}\n"
                f"Erro de validação: {erro}\n"
                "Corrija e responda somente com o JSON válido."
            )

    raise TriagemInvalidaError(texto_resposta, ultimo_erro, max_tentativas)


# def triar_mensagem(mensagem: str) -> TriagemMensagem:
#     prompt = (
#         "Classifique a mensagem de suporte abaixo e responda somente com JSON, "
#         "sem texto antes ou depois, neste formato:\n"
#         '{"intencao": "sinistro|assistencia|cobertura|franquia|outro", '
#         '"urgencia": "baixa|media|alta", '
#         '"placa_veiculo": "ABC1D23 ou null", '
#         '"dados_faltantes": ["..."], '
#         '"requer_humano": true ou false, '
#         '"resumo": "uma frase"}\n\n'
#         f"Mensagem: {mensagem}"
#     )
#     texto_resposta = _chamar_llm(prompt)
#     print(texto_resposta)  # temporário: ver a saída crua
#     return TriagemMensagem.model_validate_json(texto_resposta)