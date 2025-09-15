#metodos para listas 

lista1 = [1,2,3,4,5]

lista1.append(6) #Añade un elemnto al final de la lista 
print(lista1)

#Para agregar le pasamos el indice como primer parametro y como segundo el elemento que queremos agregar 
lista1.insert(0, 0)
print(lista1)

lista1.extend(['6', '7']) #Agrega elementos al final de la lista 
print(lista1)

#Eliminar elementos de la lista 
#Elimina la primera aparicion del elemento en la lista si hay 2 iguales solo elimina 1
lista1.remove(0)
print(lista1)

#Eliminar el ultimo elemento de la lista y lo devuelve, modifica la lista original 
#puedes psarle el indice a eliminar
ultimo = lista1.pop()
print(ultimo)

# Eliminar por lo bestia
del lista1[-1]
print(lista1)

#Eliminar todos los elementos de la lista 
lista1.clear()
print(lista1)

#Eliminar un rango de elementos 
lista1 = ["G", "O", "N", "Z", "A","L","O"]
del lista1[1:3]
print(lista1)

#Metodos de orden 
print('Ordenar listas')
numbers = [ 3, 10, 2, 8, 99, 101 ]
numbers.sort()
print(numbers)

print("Ordenear listas creando una nueva lista")
numbers = [3, 10, 2, 8, 99, 101]
sorted_numbers = sorted(numbers)
print(sorted_numbers)

print("Ordenar una lista de cadenas de texto (todo minuscula)")
frutas= ['manzana', 'pera', 'limon', 'manzana', 'pera', 'limon']
sorted_frutas = sorted(frutas)
print(sorted_frutas)

print("Ordenar una lista de cadenas de texto (mezclas mayusucula y minuscula)")
frutas = ['manza', 'Pera', 'Limón', 'manzana', 'pera', 'limón']
sorted_frutas = sorted(frutas)
print(sorted_frutas)
frutas.sort(key=str.lower) #Esto va a hacer que compare todos los elementos en lower case
print(frutas)

# Más cosas útiles 
animals = ["🐶","😺","🐮", "🐼"]
print(len(animals))                     # Cuenta elementos dentro del array
print(animals.count("🐶"))              # Cuantas veces aparece el elemento en la lista 
print("🐼" in animals)                  # Comprueba si hay un "🐼" en la lista -> True
print("🐭" in animals)                  # -> False 