"""Demonstração local de login com consulta parametrizada e dados fictícios."""

from contextlib import closing
from getpass import getpass
from hashlib import scrypt
from hmac import compare_digest
from secrets import token_bytes
import sqlite3


def resumir_senha(senha: str, sal: bytes) -> bytes:
    return scrypt(senha.encode("utf-8"), salt=sal, n=2**14, r=8, p=1)


def preparar_banco(conexao: sqlite3.Connection) -> None:
    conexao.execute(
        """
        CREATE TABLE usuarios (
            nome TEXT PRIMARY KEY,
            sal BLOB NOT NULL,
            resumo BLOB NOT NULL
        )
        """
    )
    sal = token_bytes(16)
    conexao.execute(
        "INSERT INTO usuarios (nome, sal, resumo) VALUES (?, ?, ?)",
        ("d'ávila", sal, resumir_senha("senha-da-demo", sal)),
    )


def autenticar(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    registro = conexao.execute(
        "SELECT sal, resumo FROM usuarios WHERE nome = ?",
        (nome,),
    ).fetchone()
    if registro is None:
        return False

    sal, resumo = registro
    return compare_digest(resumir_senha(senha, sal), resumo)


def main() -> None:
    with closing(sqlite3.connect(":memory:")) as conexao:
        preparar_banco(conexao)
        nome = input("Usuário: ")
        senha = getpass("Senha: ")
        if autenticar(conexao, nome, senha):
            print("Acesso permitido.")
        else:
            print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
