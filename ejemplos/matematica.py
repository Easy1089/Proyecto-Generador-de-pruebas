def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b


def es_par(n):
    return n % 2 == 0


def validar_email(texto):
    return "@" in texto and "." in texto.split("@")[-1]


def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True