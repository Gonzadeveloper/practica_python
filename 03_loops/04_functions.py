"""Definicion de una funcion 

def nombre_de_la_funcion(parametro1, parametro2, ...)
    # doscstring
    #cuerpo de la fuincion
    return valor_de_retorno # opcional

"""

# Ejemplo de una función para imprimir algo en consola 

def saludar(nombre):
    print(f"Hola {nombre}!")

saludar("Gonza") 

#Fiunciones con mas parametros 

def sumar (a, b):
    suma = a + b
    return suma

result = sumar(2, 3)
print(result)

#Documentar las funciones con docstring
def restar(a, b):
    """"Resta dos números y devuelve el resultado"""
    return a - b 
    
print(restar.__doc__)

help(restar)

# parametrod por defecto 
def multiplicar(a, b = 2):
    return a * b

print(multiplicar(2))

#Argumentos por posicion 
def describir_persona(nombre, edad, sexo):
    print(f"Soy {nombre}, tengo {edad} años y me identifico como {sexo}")

# parámetros son posicionales
describir_persona("Gonza", 28, "vaca")
describir_persona("javier", 34, "perro")
describir_persona("Maria", "gallina", 23)

#Argumentos por clave
#parámetros nombrados
describir_persona(sexo="Hombre",nombre="Gonza", edad=35)
    
# Argumentos de longitud de variable (*args)
def sumar_numetros(*args):
    suma=0
    for numero in args:
        suma += numero 
    return suma

print(sumar_numetros(1,2,3,454,5))

#Argumentos de clave-valor variable (**kwargs)
def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")
    
mostrar_informacion_de(sexo="Hombre",nombre="Gonza", edad=35)
print("\n")
mostrar_informacion_de(sexo="Hombre",nombre="Gonza", edad=35)
print("\n")
mostrar_informacion_de(nick="pheralb",es_sub=True , is_rich=True)
print("\n")
mostrar_informacion_de(super_name="felixicaza", es_modo=True, gatos=40)
print("\n")

