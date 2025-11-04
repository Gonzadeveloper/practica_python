"""
En Jurassic Park, se ha observado que los dinosaurios carnívoros, como el temible T-Rex, depositan un número par de huevos. Imagina que tienes una lista de números enteros en la que cada número representa la cantidad de huevos puestos por un dinosaurio en el parque.

Importante: Solo se consideran los huevos de los dinosaurios carnívoros (T-Rex) aquellos números que son pares.

Objetivo:
Escribe una función en Python que reciba una lista de números enteros y devuelva la suma total de los huevos que pertenecen a los dinosaurios carnívoros (es decir, la suma de todos los números pares en la lista).
"""
def count_eggs_trex(list) -> int: #la flecha indica lo que devuelve la funcion
    total_eggs = 0

    for num in list:
        if num % 2 == 0:
            total_eggs +=  num
    
    return total_eggs

print(count_eggs_trex([1,2,4]))