#Permite ejecutar un bloque de codigo si se cumple la condicion 

print("\n Bucle while:")

#Bucle con una simple condicion 
contador = 0 
while contador < 5:
    print(contador)
    contador += 1 # es super importante para evitar un bucle infinito 

# while True:   esta comentado para no afectar lo de abajo
    print("Hola")

#Utilizando la palabra break podemos romper el bucle 

print("\n Bucle while con break:")
contador = 0 

while True: 
    print(contador)
    contador += 1
    if contador == 5: 
        break #sale del bucle

while contador <= 100:
    contador += 1 
    print(contador)
    if contador % 5 == 0:
        print("El numero es multiplo de 5")
        break

#continue, que lo hace es saltar esa iteracion en concreto y continuar
print("\n Bucle continue")
contador = 0 
while contador < 10:
    contador += 1

    if contador % 2 == 0:
        continue
        #Con este continue va directo a la siguiente iteracion sin leer el codigo de abajo
    print(contador)


# else, esta condicion cuando ejecuta ?
print("\n Bucle while con else:")
contador = 0
while contador < 5:
    print(contador)
    contador += 1
else: 
    print("El bucle ha terminado")


# else, esta condicion cuando ejecuta ?
print("\n Bucle while con else:")
contador = 0
while contador < 5:
    print(contador)
    contador += 1
    break
else: 
    print("El bucle ha terminado")

#El else es util aqui porque si tuvieramos ese bloque de codigo al final sin else el break lo saltearia y nunca veriamos "El bucle ha terminado"

#Pedirle a un usuario que un nuemro tiene que se rpositivo 
#Vamos a usar un try except, para controlar posibles errores

numero  = -1 
while numero < 0:
    try:
        numero = int(input("Escribe un número postivo: "))
        if numero  < 0: 
            print("El numero debe ser positivo. Intenta otra vez, majo o maja..")
    except:
        print("Lo que introduces debe ser un numero, que si no peta! ")

print(f"El número que has introduciodo es {numero}")