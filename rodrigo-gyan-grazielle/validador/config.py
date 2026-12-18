"""Lista de tipos de compra, lida do TOML mantido pela equipe de compras (SPEC-002)."""
import os
import tomllib
from pathlib import Path

from validador.cnpj import normalizar as _so_digitos
from validador.modelos import TipoCompra

NOME_PADRAO = "tipos_compra.toml"
# O arquivo da pasta do projeto, ao lado de validador/: usado quando o diretório atual não tem um.
ARQUIVO_DO_PROJETO = Path(__file__).resolve().parent.parent / NOME_PADRAO


class ErroConfiguracao(Exception):
    """A lista de tipos de compra não existe ou está com erro (CA-04.3)."""


def _caminho_padrao() -> Path:
    """TIPOS_COMPRA_CONFIG; sem ela, o arquivo do diretório atual; sem ele, o da pasta do projeto."""
    if "TIPOS_COMPRA_CONFIG" in os.environ:
        return Path(os.environ["TIPOS_COMPRA_CONFIG"])
    no_diretorio_atual = Path(NOME_PADRAO)
    if no_diretorio_atual.exists():
        return no_diretorio_atual
    return ARQUIVO_DO_PROJETO


def carregar_tipos(caminho: Path | None = None) -> dict[str, TipoCompra]:
    """Lê os tipos de compra; sem caminho, usa o caminho padrão (ver _caminho_padrao)."""
    if caminho is None:
        caminho = _caminho_padrao()
    nome_arquivo = Path(caminho).name
    try:
        with open(caminho, "rb") as arquivo:
            dados = tomllib.load(arquivo)
    except FileNotFoundError:
        raise ErroConfiguracao(f"{nome_arquivo}: arquivo não encontrado") from None
    except OSError as erro:
        raise ErroConfiguracao(f"{nome_arquivo}: não foi possível ler o arquivo ({erro.strerror})") from None
    except tomllib.TOMLDecodeError as erro:
        raise ErroConfiguracao(f"{nome_arquivo}: {erro}") from None

    tipos = {}
    for chave, tipo in dados.items():
        if not isinstance(tipo, dict):
            raise ErroConfiguracao(f"{nome_arquivo}: tipo [{chave}] não é uma tabela")
        if not isinstance(tipo.get("cnaes", []), list):
            raise ErroConfiguracao(f"{nome_arquivo}: cnaes do tipo [{chave}] não é uma lista")
        if "nome" not in tipo:
            raise ErroConfiguracao(f"{nome_arquivo}: tipo [{chave}] sem nome")
        if "cnaes" not in tipo:
            raise ErroConfiguracao(f"{nome_arquivo}: tipo [{chave}] sem cnaes")
        cnaes = set()
        for cnae in tipo["cnaes"]:
            if not isinstance(cnae, str):
                raise ErroConfiguracao(
                    f"{nome_arquivo}: CNAE {cnae} do tipo [{chave}] precisa estar entre aspas"
                )
            digitos = _so_digitos(cnae)
            if len(digitos) != 7:
                raise ErroConfiguracao(
                    f'{nome_arquivo}: CNAE "{cnae}" do tipo [{chave}] não tem 7 dígitos'
                )
            cnaes.add(digitos)
        tipos[chave] = TipoCompra(chave, tipo["nome"], frozenset(cnaes))
    return tipos
