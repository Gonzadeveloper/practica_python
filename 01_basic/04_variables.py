#Asignar una variable
#Solo fala poner esto 

my_name = "Gonza"

print(my_name)

#Las variables se pueden reasignar en tiempo de ejecucion  

age = 28
print(age)

age = 39
print(age)


#Python es de tipado dinamico, el tipo de dato se determina en tiempo de ejecucion. Ejemplo si tenemos age con INT y luego le asginamos STR (esto es posible y va a cambiar el tipo de dato) 


#Python no realiza converiones de tipo automatico 

print(10 + "2") #esto no se puede 

print(f"Hola {my_name}, tengo {age} años") # cualquier expresion que se pueda evaluar va a funcionar 

#f-string (literal de cadena de formato) interpolar variables
print(f"Hola {my_name}, tengo {age + 5} años") # cualquier expresion que se pueda evaluar va a funcionar 

#Esto no es recomendable, pero se puede hacer s

name, age, city = "midudev", 32, "Bogota"

#convencviones de nombres de variblaes, usar Snakecase "_"

mi_nombre_de_variable = "ok"
nombre = "ok"

miNombreDeVariable = "no oK" #PascalCase
minombredevariable = "ok"

# Python no tiene cosntantes, aunque hay una convencion que es que una varibale normal use mayusculas y no deberias cambiar su valor

MI_CONSTANTE = 3.14

#cosas que no se pueden hacer a la hora de asignar varibles (nombres)

#1234_variable
#mi-variable
#mi varible


#Tipado en Python, se puede hacer pero no lo va arespetar al 100% es mas para documentar de que tipo de varible pertenece. 

is_user_logged_in: bool = True
print(is_user_logged_in)

is_user_logged_in = 42
print(is_user_logged_in) 

#si cambiamos la confi del editor, podemos hacer que subrayados nos aparezcan señalados los tipos que esten mal "is_user_logged_in = 42" deberia ir un valor como true o false  