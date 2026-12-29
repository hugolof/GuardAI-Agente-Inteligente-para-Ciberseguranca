import hashlib
import hmac
import sqlite3


def verificar_senha(senha_fornecida, hash_armazenado):
    try:
        salt_hex, digest_hex = hash_armazenado.split("$", 1)
    except ValueError:
        return False

    salt = bytes.fromhex(salt_hex)
    digest_esperado = bytes.fromhex(digest_hex)
    digest_calculado = hashlib.scrypt(
        senha_fornecida.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(usuario, senha):
    with sqlite3.connect('banco_de_dados.db') as conexao:
        cursor = conexao.cursor()
        query = "SELECT password_hash FROM usuarios WHERE username = ?"
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."

