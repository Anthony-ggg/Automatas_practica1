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
