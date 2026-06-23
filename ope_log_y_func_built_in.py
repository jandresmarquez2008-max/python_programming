#Los operadores lógicos son símbolos o palabras clave 
# que permiten combinar o modificar expresiones booleanas
# para tomar decisiones en el flujo de un programa.

#AND (ambos valores deben ser True)
edad = 18
identidad = False
certificado = True

if edad >= 18 and identidad == True:
    print("Acceso concedido")
    
elif edad >= 18 and certificado == True:
    print("Acceso limitado")
    
else:
    print("Acceso denegado")

#OR (si un valor se cumple y otro no, se ejecuta) 
edad = 18
permiso = False

if edad >= 18 or permiso == True:
    print("Puede ir a la excursión")
else:
    print("No puede ir a la excursión")
    
#NOT (invierte valores bool, si no es False, es True, si no es True, es False)
usuario_activo = True
if not usuario_activo:
    print("El usuario está inactivo")
else:
    print("El usuario está activo")
    
    
#Funciones built-in (son funciones, excepciones, tipos y objetos que ya vienen incluidos en el intérprete de Python,
# que se usan directamente sin necesidad de exportar algún módulo. Un ejemplo sería print( ).)

#len(): Se utiliza para obtener la longitud de un objeto como listas, cadenas, tuplas o dicconarios. 
# Devuelve un número entero que representa el numero de elementos o caracteres del objeto
nombre = "Andres Marquez"
contar = len(nombre)
print(contar) # 14 (incluye los espacios también)

#max(), min(): Sirven para controlar el máximo valor y valor mínimo de una secuencia o conjunto de valores. 
# Son muy versátiles y aceptan listas, tuplas,  cadenas, diccionarios e incluso múltiuples elemntos 
# separados por coma.
numeros = [1, 2, 3, 4, 5, 6,  7, 8, 9, 10]
menor = min(numeros)
mayor = max(numeros)
print(f"Numero mayor: {mayor}")
print(f"Numero menor: {menor}")

#type(): Se utiliza principalmente para identificar el tipo de un objeto o,
# en un uso más avanzado, crear clases dinámicamente.
print(type("Hola")) #<class 'str'>
print(type(10)) #<class 'int'>
print(type(1.2)) #<class 'float'>
print(type(True)) #<class 'bool'>
