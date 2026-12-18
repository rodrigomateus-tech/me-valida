"""Modo de demonstração (design, Uso e configuração): dados fictícios no lugar da BrasilAPI.

Ligado com ME_VALIDA_DEMO=1. Serve para apresentar a ferramenta sem internet e sem
gastar o limite de consultas. A página avisa que os dados são fictícios.
"""
from datetime import date

from validador.brasilapi import CAUSA_TEMPO_LIMITE, CnpjNaoEncontrado, FalhaConsulta
from validador.modelos import Empresa

CAUSA_FORA_DA_DEMONSTRACAO = "Modo de demonstração: este CNPJ não está entre os dados fictícios."

# Empresas da SPEC-002, uma para cada estado do cartão.
EMPRESAS = {
    # APTO pelo CNAE principal em Informática.
    "11222333000181": Empresa(
        razao_social="Tech Norte Informática Ltda",
        situacao="ATIVA",
        data_abertura=date(2024, 6, 13),
        cnae_principal="4751201",
        cnaes_secundarios=(),
    ),
    # APTO pelo CNAE secundário em Material de escritório.
    "12345678000195": Empresa(
        razao_social="Papelaria Horizonte Ltda",
        situacao="ATIVA",
        data_abertura=date(2020, 7, 14),
        cnae_principal="4789099",
        cnaes_secundarios=("4647801",),
    ),
    # INAPTO: baixada, aberta há pouco tempo e fora do ramo de Informática.
    "45987321000160": Empresa(
        razao_social="Comercial Vale Azul Ltda",
        situacao="BAIXADA",
        data_abertura=date(2026, 9, 11),
        cnae_principal="4711302",
        cnaes_secundarios=(),
    ),
}
CNPJ_INEXISTENTE = "99888777000100"  # INAPTO: CNPJ não encontrado
CNPJ_TEMPO_LIMITE = "22111000000100"  # NÃO VERIFICADO: tempo limite


def buscar_empresa(cnpj: str) -> Empresa:
    """Mesmo contrato de brasilapi.buscar_empresa, sem rede."""
    if cnpj == CNPJ_INEXISTENTE:
        raise CnpjNaoEncontrado(cnpj)
    if cnpj == CNPJ_TEMPO_LIMITE:
        raise FalhaConsulta(CAUSA_TEMPO_LIMITE)
    if cnpj not in EMPRESAS:
        # Fora dos dados fictícios, nada é decidido (princípio III).
        raise FalhaConsulta(CAUSA_FORA_DA_DEMONSTRACAO)
    return EMPRESAS[cnpj]
