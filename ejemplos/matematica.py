def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b


def es_par(n):
    return n % 2 == 0


def validar_email(texto):
    return "@" in texto and "." in texto.split("@")[-1]
