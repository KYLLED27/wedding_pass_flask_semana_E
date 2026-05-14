def success(data=None, message="Operação realizada com sucesso"):
    return {
        "success": True,
        "message": message,
        "data": data
    }


def error(message="Erro na operação", errors=None):
    return {
        "success": False,
        "message": message,
        "errors": errors or []
    }