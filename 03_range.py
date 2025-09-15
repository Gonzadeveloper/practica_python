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

for num in range(0, 1000000000):
    print(num)