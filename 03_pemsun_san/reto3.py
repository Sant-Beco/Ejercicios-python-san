"""Escribe un programa que pida dos números y muestre exactamente una de estas respuestas:

text
El primero es mayor
El segundo es mayor
Son iguales"""

numero_uno = int(input("ingrese un numero: "))
numero_dos = int(input("ingrese otro numero: "))

if numero_uno > numero_dos:
    print("El primero es mayor")
elif numero_uno < numero_dos:
    print("El segundo es mayor")
else:
    print("Son iguales")