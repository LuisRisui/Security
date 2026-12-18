import sqlite3


def fazer_login(usuario, senha):
    """Autentica um usuário usando parâmetros SQL vinculados.

    As senhas armazenadas devem ser hashes robustos, nunca texto puro.
    Para um sistema real, verifique o hash com Argon2id, scrypt ou bcrypt.
    """
    query = "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1"

    with sqlite3.connect("banco_de_dados.db") as conexao:
        cursor = conexao.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
