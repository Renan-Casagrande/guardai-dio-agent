
import sqlite3

def login(usuario, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()

    # Consulta protegida com parâmetros
    consulta = """
        SELECT * FROM usuarios
        WHERE usuario = ? AND senha = ?
    """

    cursor.execute(consulta, (usuario, senha))
    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return "Login realizado com sucesso!"

    return "Usuário ou senha incorretos."
