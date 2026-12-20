import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        query = "SELECT 1 FROM usuarios WHERE username = ? AND password = ?"
        resultado = conexao.execute(query, (usuario, senha)).fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."