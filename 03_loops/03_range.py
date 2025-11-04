# Permite crear una secuencia de numeros. Puede ser útil para for, pero no solo para eso 
#crea los elementos sobre la marcha 
print("\n range():")

nums = range(10)
print(type(nums))
print(type([1, 2, 3]))
print(nums)


for num in range(10):
    print(num)

# range(inicio, fin)
    
for num in range(5, 10):
    print(num)

# range(inicio, fin, paso)
for num in range(0, 10, 2):
    print(num)

for num in range(-5, 0, -1):
    print(num)

for num in range(0, 100):
    print(num)

# convertir range a list, 
# evitarlo pero en caso de ser necesario esta es la manera

nums = range(10)
list_of_nums = list(nums)
print(type(list_of_nums))

# seria para hacerlo cinco veces
contador = 0
while contador < 5:
    print("hacer cinco veces algo")
    contador += 1

for _ in range(5):
    print("hacer cinco veces algo ")