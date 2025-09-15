###
#Input para entrada de atos a travez de la consola 

nombre = input("Hola, como te llamas? \n")
print(f"Hola {nombre}, encatando de conocerte")

age = input("Cuantos años tienes? \n")
age = input(age)
print(f"Tienes {age} años")

print("Obtener multiples valores a la vez")
country, city = input("En que pais y ciudad vives \n").split()

print(f"Vives en {country}, {city}")
