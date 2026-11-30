"""Problema 2 de 20
Escribe un programa que solicite un entero y muestre exactamente una de estas respuestas:

text
Par
Impar"""

numero = int(input("Ingrese un numero: "))

modulo = numero % 2 

if modulo == 0:
    print("Par")
else:
    print("Impar")


