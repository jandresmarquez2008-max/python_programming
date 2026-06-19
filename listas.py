#Estructura de datos (es un formato especializado que permite 
# manejar, organizar, procesar y almacenar varios datos, facilitando el acceso y manipulación de estos. 
# Combina tipos de datos simples,
# en un formatos cohesivo que permite realizar operaciones complejas como 
# búsqueda, inserción, eliminación y clasificación. )

#list (listas): son estructura de datos que almacenan una colección ordenada de elementos, 
# donde cada elemento ocupa una posición llamada índice (que se cuenta desde el 0). 
# Son muy utilizadas para organizar, acceder y manipular datos eficientemente.
datos_personales = ["Andres", "Marquez", 17]
# print(datos_personales)

#acceso a elementos por índice
# print(datos_personales[0]) #"Andres"
# print(datos_personales[2]) #17

#iteración de listas
# for dato in datos_personales:
#     print("dato:", dato)
    
#insercion de nuevos elemnetos (append)
datos_personales.append("Honduras")
print(datos_personales) #['Andres', 'Marquez', 17, 'Honduras']

#eliminación de datos (remove)
datos_personales.remove("Honduras")
print(datos_personales) #['Andres', 'Marquez', 17]

#conteo de elementos (len)
print(len(datos_personales)) #3

