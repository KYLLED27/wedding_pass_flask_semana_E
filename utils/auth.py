import bcrypt
import jwt
from datetime import datetime, timedelta
from config import SECRET_KEY, JWT_EXPIRATION_HOURS

def gerar_hash_senha(senha):
    senha_bytes = senha.encode("utf-8")
    salt = bcrypt.gensalt()
    hash_senha = bcrypt.hashpw(senha_bytes, salt)
    return hash_senha.decode("utf-8")

def verificar_senha(senha_digitada, senha_hash):
    senha_bytes = senha_digitada.encode("utf-8")
    hash_bytes = senha_hash.encode("utf-8")
    return bcrypt.checkpw(senha_bytes, hash_bytes)

def gerar_token(usuario):
    payload = {
        "id": usuario["id"],
        "nome": usuario["nome"],
        "email": usuario["email"],
        "perfil": usuario["perfil"],
        "exp": datetime.utcnow() + timedelta(hours=JWT_EXPIRATION_HOURS)
    }
    
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def decodificar_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload, None
    
    except jwt.ExpiredSignatureError:
        return None, "Token expirado"
    
    except jwt.InvalidTokenError:
        return None, "Token invalido"