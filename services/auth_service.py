from repositories import usuario_repository
from validators.usuario_validator import validar_usuario, validar_login
from utils.auth import gerar_hash_senha, verificar_senha, gerar_token


def login_sessao(dados):
    erros = validar_login(dados)
    
    if erros:
        return None, erros, 400
    
    email = dados["email"].stript().lower()
    usuario = usuario_repository.buscar_por_email(email)

    if not usuario:
        return None, ["Usuário ou Senha inválidos"], 401
    
    if not verificar_senha(dados["senha", usuario["senha"]]):
        return None, ["Usuário ou Senha inválidos"], 401
    
    usuario_logado = {
        "id": usuario["id"],
        "nome": usuario["nome"],
        "email": usuario["email"],
        "perfil": usuario["perfil"]
    }
    
    return usuario_logado, None, 200



def cadastrar_usuario(dados):
    erros = validar_usuario(dados)

    if erros:
        return None, erros, 400

    email = dados["email"].strip().lower()

    if usuario_repository.buscar_por_email(email):
        return None, ["E-mail já cadastrado"], 409

    dados_usuario = {
        "nome": dados["nome"],
        "email": email,
        "senha": gerar_hash_senha(dados["senha"]),
        "perfil": dados["perfil"]
    }

    usuario = usuario_repository.inserir(dados_usuario)

    return usuario, None, 201

def login(dados):
    erros = validar_login(dados)
    
    if erros:
        return None, erros, 400
    
    email = dados["email"].strip().lower()
    usuario = usuario_repository.buscar_por_email(email)
    
    if not usuario:
        return None, ["Usuário ou Senha inválidos"], 401
    
    if not verificar_senha(dados["senha"], usuario["senha"]):
        return None, ["usuário ou senha inválidos"], 401
    
    token = gerar_token(usuario)
    
    retorno = {
        "access_token": token,
        "token_type": "Bearer",
        "usuario": {
            "id": usuario["id"],
            "nome": usuario["nome"],
            "email": usuario["email"],
            "perfil": usuario["perfil"]
        }
    }
    
    return retorno, None, 200



