#Crear archivo en Python
archivo = open("andres.txt", "w") #crea el archivo con open y se le pone el modo write
archivo.write("Me llamo Andrés, y me gust la programación") #se escribe el contenido del archivo
archivo.close() #se cierra el archivo
print("Archivo creado exitosamente")

with open("andres.txt", "w") as x:
    caracteres = x.write("Me llamo Andrés, y me gust la programación") #permite contar loscaracteres
    print(f"Se escribieron {caracteres} caracteres") #Se escribieron 42 caracteres
    
#lectura de un archivo
with open("andres.txt", "r") as a: #se abre el archivo en modo lectura
    contenido = a.read() #la variable contenido almacena la función para leer
    print(contenido) #mostrar la variable contenido: Me llamo Andrés, y me gust la programación
    a.close() #cerrar el archivo abierto
    
#Agregar texto a un archivo
archivo = open("andres.txt", "a") #La a significa add (añadir)
archivo.write("\nY todo lo que es la informática") #se escribe el texto que se desea añadir al archivo
archivo.close()
print("Se añadió nuevo texto sin problemas")

#iterar un archivo linea por linea
with open("andres.txt", "r") as a:
    for linea in a:
        print("linea:", linea)
