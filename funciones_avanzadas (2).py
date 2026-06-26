#Alcance de variables (scope)
#El scope ( o ámbito) de unba variable determina en que partes del programa se puede acceder a esa misma.
# Esto es crucial para evitar errores y asegurar que las variables se utilicen de manera efectiva.

def numero():
    x = 1
    print(x)
    
numero() #1

#argumentos múltiples (*args)
#Es una forma de de recibir un número variable de argumentos posicionales en una función.
# *args literalmente significa: “toma todos los argumentos posicionales extras y guardalos en una tupla.
# Se usa cuando no se sabe de antemano cuantos argumentos recibirá la función. 
def suma(*numeros):
    return sum(numeros)

print(suma(1, 2, 3, 4, 5)) #15

#Argumentos con clave (**kwargs)
#Es una forma de recibir un número variable de argumentos con nombre (keyword arguments) en una función, como un diccionario. 
def usuario(**datos):
    print(datos)
    
usuario(nombre = "Andres", edad = 17, pais = "Honduras")
#{'nombre': 'Andres', 'edad': 17, 'pais': 'Honduras'}

#Usar funciones como valiables

def saludar():
    return 'Hola ¿como estás?'

saludando = saludar()
print(saludando) #Hola ¿como estás?

#Funciones retornando funciones. Funciona por ejemplo en una funcion principal de aplicación que contiene funciones para usarla
def exterior():
    def interior():
        print("Hola")
    return interior()

exterior() #hola