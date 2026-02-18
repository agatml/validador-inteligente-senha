from flask import Flask, render_template, request
import re

app = Flask(__name__)

def verificar_senha(senha):
    criterios = {
        "tamanho": len(senha) >= 8,
        "maiuscula": any(c.isupper() for c in senha),
        "minuscula": any(c.islower() for c in senha),
        "numero": any(c.isdigit() for c in senha),
        "especial": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha))
    }

    pontos = sum(criterios.values())

    if pontos <= 2:
        nivel = "Fraca"
    elif pontos <= 4:
        nivel = "Média"
    else:
        nivel = "Forte"

    return nivel, criterios


@app.route("/", methods=["GET", "POST"])
def index():
    nivel = None
    detalhes = None

    if request.method == "POST":
        senha = request.form.get("senha")
        nivel, detalhes = verificar_senha(senha)

    return render_template("index.html", nivel=nivel, detalhes=detalhes)


if __name__ == "__main__":
    app.run(debug=True)
