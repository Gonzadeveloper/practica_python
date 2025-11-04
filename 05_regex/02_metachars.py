###
# 02 - Metacaracteres 
# los metacaracteres son simbolos especiales con significados especiales ESPECIFICOS EN LAS EXPRESIONES REGULARES 

import re 

# 1. el punto(.)
#coincidir con culquier cartacter excepto una nueva linea 

text = "Hola mundo, H0la de nuevo, H$la otra vez"
pattern = "H.la" # Hola, H0la, H$la va dar coincidencia con cualquier caracter que se encuntre en lugar del punto salvo un salto de linea (?)

found = re.findall(pattern, text)

if (found):
    print(found)
else: 
    print("No se ha encontrado el patrón")

text = "casa caaasa cosa cisa cesa"

matches = re.findall(pattern, text)
print(matches)

# ---------------------------

text = "Hola mundo, H0la de nuevo, H$la otra vez"
pattern = r"H.la" # Hola, H0la, H$la 

found = re.findall(pattern, text)

if (found):
    print(found)
else: 
    print("No se ha encontrado el patrón")

#Cómo usar la barra invertida para anular el significado especial de un simbolo 
text = "Mi casa es blanca. Y el coche es negro"
pattern = r"\." #como el punto tiene un significado de "comodin" con esto ignoramos ese sginificado especial y hacemos que encuntre el caracter deseado

matches = re.findall(pattern, text)

print(matches)

#\d: coincide con cualquier dígito (0-9)

text = "El número de teléfono es 123456789"
found = re.findall(r'\d{9}', text)

print(found)