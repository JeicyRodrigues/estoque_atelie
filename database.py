import mysql.connector


def conectar():
    """
    Cria e retorna uma conexão com o banco de dados MySQL.
    """
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Ni121209-',
        database='atelie_estoque'
    )
    return conn
