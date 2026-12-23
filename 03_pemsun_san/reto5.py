"""Problema 5 de 20: Contraseña
Escribe un programa que pida una contraseña y diga si es válida. Debe imprimir exactamente Válida o Inválida.

Una contraseña es válida si cumple las tres condiciones:

Tiene al menos 8 caracteres.

Contiene al menos un dígito.

No contiene espacios.

Entrada	Salida esperada
abc12345	Válida
abc1234	Inválida
abcdefgh	Inválida
abc 12345	Inválida
Antes de escribir código, responde: ¿cómo comprobarías cada condición por separado? No necesitas código exacto, solo la idea. Pista: investiga len(), el operador in y el método isdigit()."""


"""clave = str(input("Ingrese una contraseña: "))

hay_1= False

for letra in clave:
    if letra == "1":
        hay_1 = True
        if len(clave) >= 8:
                if clave.isdigit:
                    print("Válida")     
        else:
            print("Inválida")  """


clave = input("Ingrese una contraseña: ")

hay_digito = False

for letra in clave:
    if len(clave) >= 8:
        hay_digito = True

print(hay_digito)