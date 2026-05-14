from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Faça login para convinuar", "warning")
            return redirect(url_for("auth.login_page"))
        
        return func(*args, **kwargs)
    
    return wrapper

def admin_required_page(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if session.get("perfil") != "admin":
            flash("Apenas administradores podem realizar esta ação", "danger")
            return redirect(url_for("convidados.listar_page"))
        return func(*args, **kwargs)
    return wrapper

def checkin_required_page(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if session.get("perfil") not in ["admin", "recepcao"]:
            flash("Voçe não tem permisssão para realizar check-in", "danger")
            return redirect(url_for("convidados.listar_page"))
        
        return func(*args, **kwargs)
    
    return wrapper
