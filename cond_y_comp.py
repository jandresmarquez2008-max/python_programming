#Condicionales (ontroles de datos que evalúa una expresión booleana 
# para que se tomen decisiones dentro del programa , en función del resultado si es verdadero o falso, 
# se ejecute un bloque de código u otro, 
# esto permite que le programa se adapte a distintas situaciones en vez de seguir un flujo lineal.)
# Condicionales if/elif/else

#if (condicional simple)
edad = int(input("¿Cuál es tu edad master?: "))

if edad >= 18:
    print("Eres mayor de edad")
    
#else (condicional doble)
its_on = False

if its_on == True:
    print("Encendido")
    
else:
    print("Esta apagado, encendelo")
    
#elif (condicional multiple)
numero = int(input("Dame un número para evaluarlo crack: "))

if numero > 0:
    print("Master este número es positivo")
    
elif numero == 0:
    print("Papu este es el cero")
    
else:
    print("Hijo tu número es negativo")