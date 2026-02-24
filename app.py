from flask import Flask, render_template, request, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# Criar aplicação
app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua_chave_secreta'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

# Conectar banco
db = SQLAlchemy(app)

# =========================
# MODEL
# =========================
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)


# =========================
# ROTA LOGIN
# =========================
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            return "Login realizado com sucesso!"
        else:
            flash("Usuário ou senha inválidos.")

    return render_template("login.html")


# =========================
# CRIAR BANCO + USUÁRIO PADRÃO
# =========================
with app.app_context():
    db.create_all()

    # Criar usuário padrão se não existir
    if not User.query.filter_by(email="admin@email.com").first():
        user = User(email="admin@email.com")
        user.set_password("123456")
        db.session.add(user)
        db.session.commit()


# =========================
# RODAR APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)