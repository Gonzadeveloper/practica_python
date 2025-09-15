# casting de tipos, transformar un valor a otro
#Python es fuertemente tipado, no hace cambio de valores automatico 

print("Conversion de tipos")
print(type("100"))

#Esto no se puede 

print( 2 + "100")

#Esto si

print(2 + int("100"))
print(str("100") + "2")
print(float("3.1416")) 
print((int(3.1245))) #ojo porque pierde presicion

print(bool(3))
print(bool(0))
print(bool(-1))

#la unica cadena de texto que se convierte en false es la vacia 

print(bool(""))
print(bool(" "))
print(bool("false"))

#Esto provoca un value error cortando la ejecucion 
print(int("Hola mundo"))

# Elimina lo siguiente al ppunto 

print(int(2.5))
print(int(2.8))

#Redondeo 
print(round(2.5))
print(round(3.5))#redondea al par mas cercano 4, porque si siempre redondeamos hacia uno de los lados favorecemos los resultados hacia arriba o abajo
