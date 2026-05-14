from db import get_connection


def buscar_por_email(email):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    return usuario


def buscar_por_id(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, nome, email, perfil FROM usuarios WHERE id = %s", (id,))
    usuario = cursor.fetchone()

    cursor.close()
    conn.close()

    return usuario


def inserir(dados):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO usuarios (nome, email, senha, perfil) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (
        dados["nome"].strip(),
        dados["email"].strip().lower(),
        dados["senha"],
        dados["perfil"]
    ))

    conn.commit()
    novo_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return buscar_por_id(novo_id)


def listar_todos():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, nome, email, perfil FROM usuarios ORDER BY id DESC")
    usuarios = cursor.fetchall()

    cursor.close()
    conn.close()

    return usuarios