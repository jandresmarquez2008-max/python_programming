#Bucles (son estructuras de control que permite ejecutar repetidamente un bloque de código
# mientras se cumpla una condición específica.)
# for (Se utiliza cuando se conoce de antemano el número de iteraciones.)
for i in range(10):
    print("Numero:", i)
    
# i es un contador, permite que en cada iteracón se guarde el valor que se consiga
#range establece cuantas veces iterar

#while (Se emplea cuando no se conoce el número exacto de iteraciones, 
# pero se desea repetir un bloque de código mientras una condición sea verdadera.)
contador = 0

while contador <= 5:
    print(contador)
    contador += 1
    