from db import get_connection

def listar_todos():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM convidados ORDER BY id DESC")
    dados = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return dados


def buscar_por_id(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM convidados WHERE id = %s", (id,))
    convidado = cursor.fetchone()
    
    conn.close()
    cursor.close()
    
    return convidado

def buscar_por_cpf(cpf, id_ignorar=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    if id_ignorar:
        cursor.execute(
            "SELECT id FROM convidados WHERE cpf = %s",
            (cpf, id_ignorar)
        )
    else:
        cursor.execute(
            "SELECT id FROM convidados WHERE cpf = %s",
            (cpf,)
        )
        
    convidado = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    return convidado

def inserir(dados):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO convidados (nome, cpf, mesa, checkin) VALUES (%s, %s, %s, %s)",
        (dados["nome"].strip(), dados["cpf"], dados["mesa"], False)
    )

    conn.commit()
    novo_id = cursor.lastrowid
    
    cursor.close()
    conn.close()
    
    return buscar_por_id(novo_id)


def atualizar(id, dados):
    conn= get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE convidado SET nome = %s, cpf = %s, mesa = %s WHERE id = %s",
        (dados["nome"].strip(), dados["cpf"], dados["mesa"], id)
    )
    
    conn.commit()
    
    cursor.close()
    conn.close()
    
    return buscar_por_id(id)

def excluir(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute(
        "DELETE FROM convidados WHERE id = %s",
        (id,)
    )
    
    conn.commit()
    conn.close()
    
    return True

def marcar_checkin(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute(
        "UPDATE convidados SET checkin = TRUE WHERE id = %s",
        (id,)
    )
    
    cursor.close()
    conn.close()
    
    return buscar_por_id(id)

