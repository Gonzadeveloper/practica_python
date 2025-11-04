##
# 01 - Expresiones regulares
# 

""" Las expresiones regulares son una secuencia de caracteres que forman un patrón de búsqueda.
    Se utilizan para la búsqueda de cadenas de texto, validación de datos, etc. """


""" ¿Por qué aprender Regex?

- Búsqueda avanzada: Encontrar patrones específicos en textos grandes de forma rápida y precisa. (un editor de Markdown sólo usando Regex)

- Validación de datos: Asegurarte que los datos que ingresa un usuario como el email, teléfono, etc. son correctos.

- Manipulación del texto: Extraer, reemplazar y modificar partes de la cadena de texto fácilmente
"""
#1. primer paso importar el modulo de expresiones regulares "re"
#2. Crear un aptrón, que es una cade de texto que describe lo que queremos encontrar
#3. El texto donde queremos buscar 
#4. Usar la función de búsqueda de "re"
import re 

pattern = "Hola"

text = "Hola mundo"

result = re.search(pattern, text)

if result: 
    print("He encontrado el patrón en el texto")
else:
    print("No he encontrado el patron en el texto")

#group() devuelve la vadena que coincide con el pattern
print(result.group())

# .start() devuelve la posicion inicial de la coincidencia
print(result.start())

# .end() devolver la posicion final de la coincidencia 
print(result.end())

#Ejercicio 01
# Encuntra la priemra ocurrencia de la palabra "IA" en el siguiente texto
# e indica en que posicion empieza y termina la conincidencia. 

text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero solo hace falta ver cómo la puede cagar con las Regex para ir con cuidado"
pattern = "IA"
found_ia = re.search(pattern, text)

if found_ia:
    print(f"He encontrado el patrón en el texto en la posición {found_ia.start()} y termina en la posición {found_ia.end()}")
else:
    print("No he encontrado el patrón en el texto")


#----------------

### Encontrar las conincidencias de un patrón 
# .findall devuelve una lista con todas las coincidencias

text = "Me gusta Py3hon. Python es lo máximo. Aunque Python no es tan difícil, ojo con Python"
pattern = "Py.hon" # con este punto lo que le decimos es que ese caracter puede ser remplazado por cualquier otro 

matches = re.findall(pattern, text)

print(matches)

print(len(matches)) #Cuantas veces encotro la coincidencia 

#--------------------------------------

#iter() devuelve un iterador que contiene todos los resultados de la busqueda

text = "Me gusta Py3hon. Python es lo máximo. Aunque Python no es tan difícil, ojo con Python"
pattern = "Py.hon" # con este punto lo que le decimos es que ese caracter puede ser remplazado por cualquier otro 

matches = re.finditer(pattern, text)

for match in matches: 
    print(match.group(), match.start(), match.end())

# EJERCICIO 02
#Encuntra todas las ocurrencias de la palabra "midu" en el siguiente texto e indica en que posicion empieza y termina cada coincidencia y cuantas veces se encontró
text = "Este es el curso de Python de midudev. ¡Suscribte a midudev si te gusta este contenido! midu"

### MOdificadores son opciones ques e pueden agregar a un patron para cambiar su comprtamiento 

# re.IGNORECASE: Ignora las mayúsculkas y minúsculas  

text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero la ia no es tan mala. ¡Viva la Ia!"
pattern = "IA"
found = re.findall(pattern, text, re.IGNORECASE) # cone este tercer parametro hacemos que ignore la distincion entre mayusculas y minusculas 

if found: print(found)

# EJERCICIO 03
# Encuentra todas las ocurrencias de la palabra "python" en el siguiente texto, sin distinguir entre mayúsculas y minúsculas.


text = "Este es el curso de Python de midudev. ¡Suscríbete a python si te gusta este contenido! PYTHON"
pattern = "PYTHON"
found_python = re.findall(pattern, text, re.IGNORECASE)

if found_python: print(found_python) 

#### Remplazar el texto 

# .sub() reemplaza tods las coincidencis de un patrón en un texto 

text = "Hola, mundo! Hola de nuevo."
pattern = "Hola"
remplacement = "Adiós"

new_text = re.sub(pattern, remplacement, text)
print(new_text)

