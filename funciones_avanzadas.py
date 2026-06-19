#Funciones avanzadas
#El flujo de datos en una función describe como la información 
# entra, se procesa y sale dentro de esa función.
# def suma(a, b): #estblece los parámetros que deben ser introducidos
#     return a + b # + es el proceso y return permite la salida de datos

# print(suma(1, 2)) #se mostrará en la terminal el resultado: 3

def numeros():
    return int(input("Dame un número: "))

def suma(a, x):
    return(a + x)

def mostrar(resultado):
    print("Resultado:", resultado)
    
# numero_1 = numeros()
# numero_2 = numeros()
# operacion = suma(numero_1, numero_2)
# mostrar(operacion)
    
#valor por defecto
def saludar(nombre = "Anonimo"):
    print(f"Hola {nombre}, bienvenido al mundo de la programación")
    
saludar()
saludar("Andres")

#Composición de funciones
def cuadrado(x):
    return(x ** 2) 

def sumar_cuadrado(a, b):
    return cuadrado(a) + cuadrado(b) #a y b primero se multiplicarán por cuadrado y luego se suma el resultado

print(sumar_cuadrado(2, 4)) #20

#Recursión (La recursión es cuando una función se llama a sí misma.)
def contar(n):
    if n == 0:
        return
    print(n)
    contar(n - 1)
    
contar(10)
