# Función de la sucesión de Fibonacci

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n -1) + fibonacci(n -2)

print(fibonacci(8)) #0, 1, 2, 3, 5, 8, 13, (21), 34, 55...
print(fibonacci(5)) #0, 1, 2, 3, (5), 8, 13, (21), 34, 55...