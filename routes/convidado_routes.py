from flask import Blueprint, jsonify, request, render_template, redirect, url_for, flash, session
from services import convidado_service
from utils.responses import success, error
from utils.decorators import token_required, admin_required, checkin_permission_required, login_required, admin_required_page, checkin_required_page

convidado_bp = Blueprint("convidados", __name__)

@convidado_bp.route("/convidados", methods=["GET"])
@login_required
def listar_page():
    convidados = convidado_service.listar()
    return render_template("convidados.html", convidados = convidados)



@convidado_bp.route("/dashboard", methods=["GET"])
@login_required
def dashboard_page():
    dados = convidado_service.relatorio()
    return render_template("dashboard.html", relatorio = dados)

@convidado_bp.route("/convidados/<int:id>", methods=["GET"])
@token_required
def buscar():
    convidado = convidado_service.buscar(id)
    
    if not convidado:
        return jsonify(error("Convidado não encontrado")), 404
    
    return jsonify(success(convidado))

@convidado_bp.route("/convidados", methods=["POST"])
@token_required
@admin_required
def cadastrar(usuario_logado):
    dados = request.get_json()

    if not dados:
        return jsonify(error("JSON não enviado")), 400

    convidado, erros, status = convidado_service.cadastrar(dados)

    if erros:
        return jsonify(error("Erro ao cadastrar convidado", erros)), status

    return jsonify(success(convidado, "Convidado cadastrado com sucesso")), status

@convidado_bp.route("/convidados/<int:id>", methods=["PUT"])
@token_required
@admin_required
def atualizar(id):
    dados = request.get_json()
    
    if not dados:
        return jsonify(error("JSON não enviado")), 400
    
    convidado, erros, status = convidado_service.atualizar(id, dados)
    
    if erros:
        return jsonify(error("Erro ao atualizar convidado", erros)), status
    
    return jsonify(success(convidado, "Convidado atualizado com sucesso"))

@convidado_bp.route("/convidados/<int:id>", methods=["DELETE"])
@token_required
@admin_required
def excluir(id):
    ok, erros, status = convidado_service.excluir(id)
    
    if erros:
        return jsonify(error("Erro ao excluir convidado", erros)), status
    
    return jsonify(success(None, "Convidado removido com sucesso"))

@convidado_bp.route("/convidados/<int:id>", methods=["POST"])
@token_required
@admin_required
@checkin_permission_required
def checkin(usuario_logado, id):
    convidado, erros, status = convidado_service.checkin(id)
    
    if erros:
        return jsonify(error("Erro ao realizar Check-in", erros)),status
    
    return jsonify(success(convidado, "checkin realizado com sucesso"))

@convidado_bp.route("/relatorio", methods=["GET"])
def relatorio():
    return jsonify(success(convidado_service.relatorio))

@convidado_bp.route("/convidados", methods=["GET"])
@token_required
def listar(usuario_logado):
    return jsonify(success(convidado_service.listar()))


    
    