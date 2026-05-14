from flask import Flask, redirect, url_for
from routes.convidado_routes import convidado_bp
from routes.auth_routes import auth_bp
from config import SECRET_KEY

app = Flask(__name__)

app.secret_key = SECRET_KEY

app.register_blueprint(convidado_bp)
app.register_blueprint(auth_bp)

@app.route("/")
def home():
    return redirect(url_for("auth.login_page"))

if __name__ == "__main__":
    app.run(debug=True)