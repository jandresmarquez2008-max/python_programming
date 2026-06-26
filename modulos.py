#Modulos (son archivos que contienen código relacionado entre sí, 
# como funciones, clases, procedimientos y variables, y 
# que abordan una funcionalidad específica dentro de un programa mayor.)

#para llamar a un módulo se usa import
import math
print(math.sqrt(16)) #4.0

#importar una sola función
from math import pi
print(pi) #3.141592653589793

#importar con un alias
import math as m
print(m.sqrt(20)) #4.47213595499958

#Módulo de random
import random
numero_float = random.random() #devuelve un número float entre 0.0, 1.0
print(numero_float) #0.2784240473207592

aleatorio = random.randint(1, 10) #Entero aleatorio entre a y b (incluidos)
print(aleatorio) #9 en el primer intento

aleatorio_flotante = random.uniform(1.5, 5.5) #Flotante aleatorio entre a y b
print(aleatorio_flotante) #2.883876816547104

elemento_alea = random.choice(['rojo', 'azul']) #Elemento aleatorio de una secuencia no vacía
print(elemento_alea) #rojo



