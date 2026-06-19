#Diccionario/dict ( es una estructura de datos que almacena inforamción en pares clave-valor. 
# Clave (key) es le identificador único para acceder a un valor. 
# Valor (value) es el dato asociado a la clave.)
usuario = {
    "nombre" : "Andres",
    "apellido" : "Marquez",
    "edad" : 17,
    "pais" : "Honduras",
    "oficio" : "programador"
}

print(usuario) #{'nombre': 'Andres', 'apellido': 'Marquez', 'edad': 17, 'pais': 'Honduras', 'oficio': 'programador'}

#mostrar una clave
print(usuario["nombre"]) #Andres

#modificación de valores
paises_y_capitales = {
    "Guatemala" : "Ciudad de Guatemala",
    "Belice" : "Belopan",
    "El Salvador" : "San Salvador",
    "Honduras" : "San Pedro Sula",
    "Nicaragua" : "Managua",
    "Costa Rica" : "San José",
    }

paises_y_capitales["Honduras"] = "Tegucigalpa"
paises_y_capitales["Panamá"] = "Ciudad de Panama"
print(paises_y_capitales)
#{'Guatemala': 'Ciudad de Guatemala', 'Belice': 'Belopan', 'El Salvador': 'San Salvador',
# 'Honduras': 'Tegucigalpa', 'Nicaragua': 'Managua',
# 'Costa Rica': 'San José', 'Panamá': 'Ciudad de Panama'}

#Eliminación de datos (del)
genero_musical = {
    "rock" : "What I´ve have done",
    "phonk" : "No batidao",
    "pop" : "Dynamite",
    "clasica" : "Winter"
}

del genero_musical["phonk"]
print(genero_musical)

#iteración de diccionario
for dato in usuario:
    print(dato, ":", usuario[dato])