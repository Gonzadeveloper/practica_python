#Crear listas 

print("\n Crear listas")
lista1 = [1,2,3,4,5] #lista de enteros 
lista2 = ["manzanas", "peras", "platanos"] #lista de strigns
lista3 = [1, "hola", 3.14, True] #lista de tipos mixtos

lista_vacia = []
lista_de_listas = [[1,2], [3,4]]
matrix = [[1,2], [2,3], [4,5]]

print(lista1)
print(lista2)
print(lista3)
print(lista_vacia)
print(lista_de_listas)
print(matrix)

#Acceder a elementos por índice
print("\n Acceso a elementos por índice")
print(lista2[0])    # manzanas
print(lista2[1])    # Peras
print(lista2[-1])   # plátanos
print(lista2[-2])   # peras

print(lista_de_listas[1][0])

#Slicing (rebanado) de listas 
# lista1[desde:hasta:paso]
lista1 = [1,2,3,4,5]
print(lista1[1:4])  
print(lista1[:3])
print(lista1[3:])
print(lista1[:]) #esto hace una copia de la lista

#Hay mas magia 
lista1 = [1 ,2 ,3 ,4 ,5 ,6 ,7 ,8 ]
print(lista1[::2]) #para devolver indices pares aprovechando qeu va de 2 en 2 
print(lista1[::-1]) # para devolver indices inversos 

#Modificar una lista 
lista1[0] = 20 #le estamos asignando valor al primer lugar en la lsita 

#Añadir elemento a una lista 

lista1 = lista1 + [9, 10, 11]
print(lista1)

# forma mas corta y eficiente 
lista1 += [12, 13, 14]

# Recuperar la logitud de una lsita 
print("La longitud de la lista es:", len(lista1))


