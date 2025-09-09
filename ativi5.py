numero1 = int(input("digite o numero:"))
numero2 = int(input("digite o segundo numero"))

def maior_numero(a,b):
    if a>b:
        print("e maior")

    elif a == b:
        print("sao iguais")
    else:
        print("e menor")       
    maior_numero(numero1,numero1)   

