#Sentencias condicionales(if, elif, else)
import os 
os.system("clear")  

print("\n Sentencia simple condicional")

edad = 18 
if edad >= 18:
    print("Eres mayor de edad")

edad = 14 
if edad >= 18:
    print("Eres mayor de edad")

print("\n Sentencia condicional con else")

edad = 15
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad ")

print("\n Sentencia condicional con elif")

nota = 7 

if nota >= 9:
    print("Sobresaliente!")
elif nota >= 7:
    print("Notable!")
elif nota >= 5:
    print("Aprobado!")
else: 
    print("No esta calificado!") 

print("\n Condiciones multiples")
edad = 25
tiene_carnet = True 

if edad >= 18 and tiene_carnet:
    print("Puedes conducir")
else: 
    print("POLICIA!!!!")

# Un pueblo de isla Margarita 

if edad >= 19 or tiene_carnet:
    print("Puedes conducir en la Isla Margarita")
else:
    print("Paga al policia y te deja conducir")

es_fin_de_semana = False

if not es_fin_de_semana:
    print("Hay que trabajar!")

print("\n Anidar condicionales")

edad = 20 
tiene_dinero = True

if edad >= 18:
    if tiene_dinero:
        print("Puedes ir a la discoteca")
    else:
        print("Quedate en casa")
else:
    print("No puedes entrar a la disco")

#mismo resultado logica mas simple 
if edad < 18:
    print("No puedes entrar a la disco")
elif tiene_dinero:
    print("Puedes ir a la discoteca")
else:
    print("Quedate en casa ")


numero = 5 
if numero: #True
    print("El numero no es cero")

#Porque 0 es false
numero = 0 
if numero: #False
    print("Aquí no entrará nunca")

# una cadena de texto vacia tambien daria flase enun condicional 

nombre = ""
if nombre:
    print("El nombre no es vacío")

print("\n La condicion ternaria:")
# es una forma consisa de un if-else en una linea de codigo 
#[codigo si cumple la condicion] if [condicion] else [codigo si lo cumple]

edad = 17
mensaje = "Es mayor de edad" if edad >= 18 else "Es menor de edad"
print(mensaje)


