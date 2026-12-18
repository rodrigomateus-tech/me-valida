"""Testes dos modelos compartilhados (SPEC-002 T01)."""
import dataclasses

import pytest

from validador.modelos import Resultado, Status, TipoCompra


def test_resultado_e_imutavel():
    resultado = Resultado(
        status=Status.APTO,
        cnpj="11.222.333/0001-81",
        tipo_nome="Informática",
        razao_social="Tech Norte Informática Ltda",
        motivos=(),
        cnae_ramo="4751201",
        ramo_principal=True,
    )

    with pytest.raises(dataclasses.FrozenInstanceError):
        resultado.status = Status.INAPTO


def test_status_nao_verificado_e_exibido_com_acento_e_espaco():
    assert Status.NAO_VERIFICADO.value == "NÃO VERIFICADO"
    assert Status.APTO.value == "APTO"
    assert Status.INAPTO.value == "INAPTO"


def test_resultado_tem_campos_opcionais_vazios_por_padrao():
    resultado = Resultado(status=Status.NAO_VERIFICADO, cnpj="22.111.000/0001-00", tipo_nome="Limpeza",
                          causa="A resposta da Receita Federal não pôde ser lida.")

    assert resultado.razao_social is None
    assert resultado.motivos == ()
    assert resultado.cnae_ramo is None
    assert resultado.ramo_principal is None


def test_tipo_compra_e_imutavel():
    tipo = TipoCompra(chave="limpeza", nome="Limpeza", cnaes=frozenset({"4649408", "8121400"}))

    with pytest.raises(dataclasses.FrozenInstanceError):
        tipo.nome = "Outro"


# Invariantes do Resultado (SPEC-002): combinações impossíveis não chegam à tela.
@pytest.mark.parametrize(
    "campos",
    [
        {"status": Status.APTO, "cnae_ramo": "4751201", "ramo_principal": True, "motivos": ("CNPJ inválido",)},
        {"status": Status.APTO, "cnae_ramo": "4751201", "ramo_principal": True, "causa": "Tempo limite"},
        {"status": Status.APTO},
        {"status": Status.INAPTO},
        {"status": Status.INAPTO, "motivos": ("a", "b", "c", "d")},
        {"status": Status.INAPTO, "motivos": ("CNPJ inválido",), "causa": "Tempo limite"},
        {"status": Status.INAPTO, "motivos": ("CNPJ inválido",), "cnae_ramo": "4751201", "ramo_principal": True},
        {"status": Status.NAO_VERIFICADO},
        {"status": Status.NAO_VERIFICADO, "causa": "Tempo limite", "motivos": ("CNPJ inválido",)},
        {"status": Status.NAO_VERIFICADO, "causa": "Tempo limite", "razao_social": "Tech Norte Informática Ltda"},
    ],
    ids=[
        "apto_com_motivo", "apto_com_causa", "apto_sem_cnae_do_ramo",
        "inapto_sem_motivo", "inapto_com_4_motivos", "inapto_com_causa", "inapto_com_cnae_do_ramo",
        "nao_verificado_sem_causa", "nao_verificado_com_motivo", "nao_verificado_com_razao_social",
    ],
)
def test_resultado_recusa_combinacao_impossivel(campos):
    with pytest.raises(ValueError):
        Resultado(cnpj="11.222.333/0001-81", tipo_nome="Informática", **campos)
