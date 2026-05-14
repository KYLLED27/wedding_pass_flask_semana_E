from flask import Blueprint, jsonify, request , render_template, redirect, url_for, session, flash
from services import auth_service
from repositories import usuario_repository
from utils.responses import success,error
from utils.decorators import token_required, login_required

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET"])
def login_page():
    return render_template("login.html")

@auth_bp.route("/login", methods=["POST"])
def login_form():
    dados = {
        "email": request.form.get("email"),
        "senha": request.form.get("senha")
    }
    
    usuario, erros, status = auth_service.login_sessao(dados)

    if erros:
        flash(erros[0], "danger")
        return redirect(url_for("auth.login_page"))
    
    session["usuario_id"] = usuario["id"]
    session["usuario_nome"] = usuario["nome"]
    session["email"] = usuario["email"]
    session["perfil"] = usuario["perfil"]
    
    flash("login realizado com sucesso", "success")
    return redirect(url_for("convidados.dashboard_page"))


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("Você saiu", "info")
    return redirect(url_for("auth.login_page"))


@auth_bp.route("me", methods=["GET"])
@login_required
def me_page():
    usuario = {
        "id": session.get("usuario_id"),
        "nome": session.get("usuario_nome"),
        "email": session.get("email"),
        "perfil": session.get("perfil")    
    }   
    
    return render_template("me.html", usuario=usuario)
    
    
@auth_bp.route("/usuarios", methods=["POST"])
def cadastrar_usuario():
    dados = request.get_json()

    if not dados:
        return jsonify(error("JSON não enviado")), 400

    usuario, erros, status = auth_service.cadastrar_usuario(dados)

    if erros:
        return jsonify(error("Erro ao cadastrar usuário", erros)), status

    return jsonify(success(usuario, "Usuário cadastrado com sucesso")), status

@auth_bp.route("/usuarios", methods=["GET"])
@token_required
def listar_usuarios(usuario_logado):
    usuarios = usuario_repository.listar_todos()
    return jsonify(success(usuarios))

@auth_bp.route("/login", methods=["POST"])
def login():
    dados = request.get_json()
    
    if not dados:
        return jsonify(error("JSON não enviado"))
    
    resultado, erros, status = auth_service.login(dados)
    
    if erros:
        return jsonify(error("Erro ao fazer login", erros)), status
    
    return jsonify(success(resultado, "Login realizado com sucesso")), status


@auth_bp.route("/me", methods=["GET"])
@token_required
def me(usuario_logado):
    return jsonify(success(usuario_logado, "Usuário autenticado"))

