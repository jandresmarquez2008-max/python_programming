#Manejo de errores (try/except)

#En Python, “try” y ”except” se usan para manejar errores (excepciones)
# y evitar que el programa se detenga abruptamente cuando ocurre un problema.

try:
    number = int(input("Dame un número: "))
    print(number * 2)
    
except ValueError:
    print("Error eso no es un número")
    
#Con bucle 
while True:
    try:
        number = int(input("Dame un número: "))
        print(number * 2)
        break
    except:
        print("Error eso no es un número")
        
#Robustez( la capacidad de un sistema para manejar excepciones(errores)
# y entradas inesperadas sin fallar, garantizando su funcionamiento correcto en diversas condiciones.)

#función para dividir que maneje el error del cero
def division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("No se puede dividir por 0")
        return None
            
operacion = division(2, 0)
print(operacion)
    