import sqlite3

def autenticar_usuario(username, password, verificar_hash):
    with sqlite3.connect("usuarios_lab.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        )
        usuario = cursor.fetchone()

    if usuario and verificar_hash(password, usuario[2]):
        return usuario
    return None