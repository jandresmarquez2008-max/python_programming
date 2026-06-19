# Funciones[def] (es un bloque de código reutilizable que ejecuta una tarea específica
# al recibir parámetros (datos de entrada) para devolver resultados.
# Permite dividir un programa en partes más pequeñas y manejables,
# facilitando su desarrollo, mantenimiento y comprensión.)

#función básica
def HelloWorld(): #creación de una función
    print("Hello World") #acción de la función
    
# HelloWorld() #se llama a la función 

#funciones con parámetros
def saludar(nombre): #se crea función que tenga parametro para ejecutar un accion
    print(f"Hola {nombre} bienvenido a Python") #acción con el parámetro 

# saludar("Andres") #ejecutar la función pasandole el argumento "Andres"

#función con return
def suma(a, b):
    return a + b

suma(1, 2) #no devuelve nada
print(suma(1, 2)) #devuelve 3

#Modularidad
# La modularidad es dividir un programa en partes pequeñasy manejables llamadas módulos.
# Cada módulo tiene una función específica y bien definida dentro del sistema, 
# lo que permite organizar el código de manera más eficiente y facilitar su mantenimiento.
# Un módulo es una unidad independiente que puede ser desarrollada, probada y reutilizada 
# sin afectar a otros módulos.
# Esto ayuda a evitar la creación de programas monolíticos y difíciles de gestionar.


