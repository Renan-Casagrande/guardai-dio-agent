
import sqlite3

def login(usuario, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()

    # Consulta vulnerável: concatena diretamente os dados recebidos
    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )

    cursor.execute(consulta)
    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return "Login realizado com sucesso!"

    return "Usuário ou senha incorretos."
