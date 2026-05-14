from repositories import convidado_repository
from validators.convidado_validator import validar_convidado

def listar():
    return convidado_repository.listar_todos()


def buscar(id):
    return convidado_repository.buscar_por_id(id)

def cadastrar(dados):
    erros = validar_convidado(dados)
    
    if erros:
        return None, erros, 400
    
    if convidado_repository.buscar_por_cpf(dados["cpf"]):
        return None, ["cpf já cadastrado"], 409
    
    convidado =convidado_repository.inserir(dados)
    
    return convidado, None, 201

def atualizar(id, dados):
    convidado = convidado_repository.buscar_por_id(id)
    
    if not convidado:
        return None, ["convidado não encontrado"], 404
    
    erros = validar_convidado(dados)
    
    if erros:
        return None, erros, 400
    
    if convidado_repository.buscar_por_cpf(dados["cpf"], id_ignorar=id):
        return None, ["CPF já cadastrado"], 409
    
    atualizado = convidado_repository.buscar_por_id(id)
    
    return atualizado, None, 200

def excluir(id):
    convidado = convidado_repository.buscar_por_id(id)
    
    if not convidado:
        return None, ["Convidado não encontrado"], 404
    
    convidado_repository.excluir(id)
    
    return True, None, 200

def checkin(id):
    convidado = convidado_repository.buscar_por_id(id)
    
    if not convidado:
        return None, ["Convidado não encontrado"], 404
    
    if convidado["checkin"]:
        return None, ["Check-in já realizado"], 409
    
    atualizado = convidado_repository.marcar_checkin(id)
    
    return atualizado, None, 200

def relatorio():
    convidados = convidado_repository.listar_todos()
    total = len(convidados)
    confirmados = len([c for c in convidados if c["checkin"]])
    pendentes = total - confirmados
    
    return {
        "total": total,
        "confirmados": confirmados,
        "pendentes": pendentes
    }
