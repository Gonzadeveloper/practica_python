# bucles for 
# permiten ejecutar un bucle de codigo repetidamente
# mientras ITERA un terable o una lista

print("\nBucle for:")

#Iterar una lista 

frutas = ["manzana", "pera", ",mandarina"]
for fruta in frutas:
    print(fruta)

#Iterar sobre cualquier cosa que sea iterable
cadena = "gonzadev"
for caracter in cadena:
    print(caracter)

#Enumerate()
frutas = ["manzana", "pera", ",mandarina"]
for index, fruta in enumerate(frutas):
    print(f"El indice es {index} y la fruta es {fruta}")

# bucles anidados 
letras = ['A', 'B', 'C']
numeros = [1, 2, 3]

for letra in letras: 
    for numero in numeros:
        print(f"{letra}{numero}")

# break 
print("\n break:")
animales = ["perro", "gato", "raton", "loro", "pez", "canario"]
for idx, animal in enumerate(animales):
    if animal == "loro":
        print(f"El loro esta escondido en el indice {idx}")
        break

#continue
print("\n continue:")
animales = ["perro", "gato", "raton", "loro", "pez", "canario"]
for idx, animal in enumerate(animales):
    if animal == "loro":
        continue
    print(animal)

# Comprension de listas (list comprehension)
animales = ["perro", "gato", "raton", "loro", "pez", "canario"]
animales_mayusuclas = [animal.upper() for animal in animales]
print(animales_mayusuclas)

# Muestra los números pares de una lista 
pares = [num for num in [1, 2, 3, 4, 5, 6] if num % 2 == 0]
print(pares)


