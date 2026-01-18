def DniTygodnia():
    lista = [
        "poniedzialek",
        "wtorek",
        "sroda",
        "czwartek",
        "piatek",
        "sobota",
        "niedziela",
    ]
    for i in lista:
        yield from i
