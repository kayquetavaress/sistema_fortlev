import hashlib
import hmac
import os
import secrets
from datetime import datetime

import pandas as pd


ARQUIVO_USUARIOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "usuarios.csv"
)
ITERACOES_HASH = 310_000
COLUNAS_USUARIOS = [
    "usuario",
    "nome",
    "salt",
    "senha_hash",
    "criado_em"
]


def carregar_usuarios():
    if os.path.exists(ARQUIVO_USUARIOS):
        return pd.read_csv(
            ARQUIVO_USUARIOS,
            sep=";",
            dtype=str,
            keep_default_na=False
        )

    return pd.DataFrame(columns=COLUNAS_USUARIOS)


def autenticar_usuario(usuario, senha):
    usuario_digitado = str(usuario).strip().casefold()
    usuarios = carregar_usuarios()

    if usuarios.empty:
        return None

    correspondencias = usuarios[
        usuarios["usuario"].str.casefold() == usuario_digitado
    ]

    if correspondencias.empty:
        return None

    conta = correspondencias.iloc[0]
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        str(senha).encode("utf-8"),
        bytes.fromhex(conta["salt"]),
        ITERACOES_HASH
    ).hex()

    if hmac.compare_digest(senha_hash, conta["senha_hash"]):
        return {
            "usuario": conta["usuario"],
            "nome": conta["nome"]
        }

    return None


def criar_usuario(usuario, nome, senha, usuarios_existentes=()):
    usuario = str(usuario).strip().casefold()
    nome = str(nome).strip()

    if not usuario or not nome or not senha:
        return False, "Preencha usuário, nome e senha."

    if any(
        usuario == str(existente).strip().casefold()
        for existente in usuarios_existentes
    ):
        return False, "Esse nome de usuário já está em uso."

    usuarios = carregar_usuarios()

    if not usuarios.empty and (
        usuarios["usuario"].str.casefold() == usuario
    ).any():
        return False, "Esse nome de usuário já está em uso."

    if len(senha) < 8:
        return False, "A senha deve ter pelo menos 8 caracteres."

    salt = secrets.token_bytes(16)
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES_HASH
    ).hex()

    novo_usuario = pd.DataFrame([{
        "usuario": usuario,
        "nome": nome,
        "salt": salt.hex(),
        "senha_hash": senha_hash,
        "criado_em": datetime.now().isoformat(timespec="seconds")
    }])

    usuarios = pd.concat(
        [usuarios, novo_usuario],
        ignore_index=True
    )
    usuarios.to_csv(
        ARQUIVO_USUARIOS,
        index=False,
        sep=";"
    )

    return True, "Acesso criado com sucesso."


def listar_usuarios():
    usuarios = carregar_usuarios()
    return usuarios[["usuario", "nome", "criado_em"]]
