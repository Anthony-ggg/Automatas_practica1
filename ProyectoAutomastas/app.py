from flask import Flask, render_template, request

# 🔥 IMPORTAR FUNCIONES
from funciones import (
    generar_cadenas,
    pertenece,
    union,
    concatenacion,
    kleene_star,
    kleene_plus,
    analizar_crecimiento
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            operacion = request.form.get("operacion")

            if operacion == "generar":
                alfabeto = request.form.get("alfabeto")
                n = request.form.get("n")

                if not alfabeto or not n:
                    raise ValueError("Debe ingresar alfabeto y número de iteraciones")

                cadenas = generar_cadenas(alfabeto.split(","), int(n))

                resultado = {
                    "tipo": "lista",
                    "datos": cadenas,
                    "cantidad": len(cadenas)
                }

            elif operacion == "pertenece":
                cadena = request.form.get("cadena")
                lenguaje = request.form.get("lenguaje")

                if not cadena or not lenguaje:
                    raise ValueError("Debe ingresar cadena y lenguaje")

                lenguaje = lenguaje.split(",")
                resultado = "Sí pertenece" if pertenece(cadena, lenguaje) else "No pertenece"

            elif operacion == "union":
                L1 = request.form.get("L1")
                L2 = request.form.get("L2")

                if not L1 or not L2:
                    raise ValueError("Debe ingresar ambos lenguajes")

                res = union(L1.split(","), L2.split(","))

                resultado = {
                    "tipo": "lista",
                    "datos": res,
                    "cantidad": len(res)
                }

            elif operacion == "concat":
                L1 = request.form.get("L1")
                L2 = request.form.get("L2")

                if not L1 or not L2:
                    raise ValueError("Debe ingresar ambos lenguajes")

                res = concatenacion(L1.split(","), L2.split(","))

                resultado = {
                    "tipo": "lista",
                    "datos": res,
                    "cantidad": len(res)
                }

            elif operacion == "kleene":
                lenguaje = request.form.get("lenguaje")
                n = request.form.get("n")

                if not lenguaje or not n:
                    raise ValueError("Debe ingresar lenguaje y número de iteraciones")

                res = kleene_star(lenguaje.split(","), int(n))

                resultado = {
                    "tipo": "lista",
                    "datos": res,
                    "cantidad": len(res)
                }

            elif operacion == "kleene_plus":
                lenguaje = request.form.get("lenguaje")
                n = request.form.get("n")

                if not lenguaje or not n:
                    raise ValueError("Debe ingresar lenguaje y número de iteraciones")

                res = kleene_plus(lenguaje.split(","), int(n))

                resultado = {
                    "tipo": "lista",
                    "datos": res,
                    "cantidad": len(res)
                }

            elif operacion == "crecimiento":
                lenguaje = request.form.get("lenguaje")

                if not lenguaje:
                    raise ValueError("Debe ingresar un lenguaje")

                resultado = analizar_crecimiento(lenguaje.split(","))

        except ValueError as e:
            error = str(e)

        except Exception:
            error = "Error inesperado. Verifique los datos."

    return render_template(
        "index.html",
        resultado=resultado,
        error=error,
        form_data=request.form
    )


if __name__ == "__main__":
    app.run(debug=True)
