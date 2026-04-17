from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------- FUNCIONES ----------------

def generar_cadenas(alfabeto, max_len):
    resultado = [""]
    for i in range(1, max_len + 1):
        nuevas = []
        for cadena in resultado:
            for simbolo in alfabeto:
                nuevas.append(cadena + simbolo)
        resultado += nuevas
    return list(set(resultado))


def pertenece(cadena, lenguaje):
    return cadena in lenguaje


def union(L1, L2):
    return list(set(L1 + L2))


def concatenacion(L1, L2):
    return [x + y for x in L1 for y in L2]


def kleene_star(L, max_iter):
    resultado = [""]
    actual = [""]

    for _ in range(max_iter):
        nuevo = [x + y for x in actual for y in L]

        for elem in nuevo:
            if elem not in resultado:
                resultado.append(elem)

        actual = nuevo

    return resultado


def kleene_plus(L, max_iter):
    return [x for x in kleene_star(L, max_iter) if x != ""]


def analizar_crecimiento(L):
    resultados = []
    for i in range(1, 6):
        res = kleene_star(L, i)
        resultados.append({
            "iteracion": i,
            "cantidad": len(res)
        })
    return resultados


# ---------------- RUTA PRINCIPAL ----------------

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None

    if request.method == "POST":
        operacion = request.form["operacion"]
        alfabeto = request.form.get("alfabeto", "")

        if operacion == "generar":
            alfabeto = alfabeto.split(",")
            n = int(request.form["n"])
            cadenas = generar_cadenas(alfabeto, n)

            resultado = {
                "tipo": "lista",
                "datos": cadenas,
                "cantidad": len(cadenas)
            }

        elif operacion == "pertenece":
            cadena = request.form["cadena"]
            lenguaje = request.form["lenguaje"].split(",")

            resultado = "Sí pertenece" if pertenece(cadena, lenguaje) else "No pertenece"

        elif operacion == "union":
            L1 = request.form["L1"].split(",")
            L2 = request.form["L2"].split(",")
            res = union(L1, L2)

            resultado = {
                "tipo": "lista",
                "datos": res,
                "cantidad": len(res)
            }

        elif operacion == "concat":
            L1 = request.form["L1"].split(",")
            L2 = request.form["L2"].split(",")
            res = concatenacion(L1, L2)

            resultado = {
                "tipo": "lista",
                "datos": res,
                "cantidad": len(res)
            }

        elif operacion == "kleene":
            L = request.form["lenguaje"].split(",")
            n = int(request.form["n"])
            res = kleene_star(L, n)

            resultado = {
                "tipo": "lista",
                "datos": res,
                "cantidad": len(res)
            }

        elif operacion == "kleene_plus":
            L = request.form["lenguaje"].split(",")
            n = int(request.form["n"])
            res = kleene_plus(L, n)

            resultado = {
                "tipo": "lista",
                "datos": res,
                "cantidad": len(res)
            }

        elif operacion == "crecimiento":
            L = request.form["lenguaje"].split(",")
            resultado = analizar_crecimiento(L)

    return render_template("index.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)
