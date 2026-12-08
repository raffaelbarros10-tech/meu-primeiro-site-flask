from flask import Flask, render_template

# Criando a aplicação Flask
app = Flask(__name__)


# ==================================
# PÁGINA INICIAL
# ==================================

@app.route("/")
def homepage():
    return render_template("homepage.html")


# ==================================
# PÁGINA DE CONTATOS
# ==================================

@app.route("/contatos")
def contatos():
    return render_template("contatos.html")


# ==================================
# PÁGINA DE USUÁRIOS
# ==================================

@app.route("/usuarios/<nome_usuario>")
def usuarios(nome_usuario):
    return render_template(
        "usuarios.html",
        nome_usuario=nome_usuario
    )


# ==================================
# EXECUTAR A APLICAÇÃO
# ==================================

if __name__ == "__main__":
    app.run(debug=True)