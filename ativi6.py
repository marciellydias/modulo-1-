numero = int(input("digite um numero:"))

def eh_positivo(numero):
    if numero>0:
        print("positivo")

    elif 0==numero:
        print("zero")

    else:
        print("negativo")

eh_positivo(numero)                 