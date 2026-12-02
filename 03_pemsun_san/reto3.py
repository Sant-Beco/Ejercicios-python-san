"""Escribe un programa que pida dos números y muestre exactamente una de estas respuestas:

text
El primero es mayor
El segundo es mayor
Son iguales"""

numeero_uno = int(input("ingrese un numero: "))
numeero_dos = int(input("ingrese otro numero: "))

if numeero_uno > numeero_dos:
    print("El primero es mayor")