import sqlite3


def login(username: str, password: str) -> bool:
    """Exemplo propositalmente vulnerável a SQL Injection para testes em ambiente de teste."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES ('admin', 'segredo123')")

    # VULNERABILIDADE: concatenação direta da entrada do usuário na query SQL
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user is not None


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(usuario, senha):
        print("Login realizado com sucesso!")
    else:
        print("Credenciais inválidas.")
