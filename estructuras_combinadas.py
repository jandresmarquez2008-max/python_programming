#Estructura de datos combinadas
#Una estructura de datos compuesta es una colección ordenada (listas) 
# de elementos heterogéneos estructurados por clave (diccionarios)
estudiantes = [
    {"nombre" : "Andres", "edad" : 17, "pais" : "Honduras"},
    {"nombre" : "Carlos", "edad" : 18, "pais" : "México"},
    {"nombre" : "José", "edad" : 21, "pais" : "Argentina"}
]

# print(estudiantes)

#iteración
# for estudiante in estudiantes:
#     print(estudiante["nombre"], estudiante["edad"], estudiante["pais"])
    
#agregar dict a la lista
nuevo_estudiante = {"nombre" : "Daniel", "edad" : 16, "pais" : "El Salvador"}
estudiantes.append(nuevo_estudiante)
# print(estudiantes)

#Acceso por referencia
busqueda = input("¿A quien buscas crack?: ")

for estudiante in estudiantes:
    if estudiante["nombre"] == busqueda:
        print("Encontrado:", estudiante)
