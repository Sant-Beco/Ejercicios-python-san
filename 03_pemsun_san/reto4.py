"""Problema 4 de 20
Escribe un programa que pida un entero positivo n y use un for para recorrer los números del 1 al n. Debe contar cuántos números son múltiplos de 3 y no son 
múltiplos de 5, y mostrar:

Total: 4
Entrada	Salida esperada
10	Total: 3
15	Total: 4
1	Total: 0
Antes de escribir código, resuelve n = 15 a mano y responde:

¿Qué números del 1 al 15 cumplen la regla?

¿Qué necesita recordar el programa mientras recorre los números?

Envía esas dos respuestas junto con tu código y la salida de las tres pruebas.

Resuelvo n 15 a mano 

"""

"""Pseudo codigo


primero necesito los datos en este caso un numero entero


    
input entero

calculos """

contador = 0

numero = int(input("Ingrese un numero entero: "))


for i in range(1, numero + 1):

    if i % 3 == 0 and i % 5 != 0:
        contador = contador + 1 


print(f"Total: {contador}")



 