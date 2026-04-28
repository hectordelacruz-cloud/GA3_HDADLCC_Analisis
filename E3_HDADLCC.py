#Bucles en Python

# Mostramos un titulo descriptivo para que el usuario sepa qué hace el programa
print(" --- PROGRAMA 3: --- Simulacion de Logs de Error --- ")

# Solicitamos al usuario cuantos errores desea simular
# Utilizamos input() para capturar el dato y lo convertimos a entero con int()
errores = int(input("¿Cuantos errores desea simular ?: "))

# Iniciamos un bucle for que se repetirá desde 1 hasta el número ingresado por el usuario
# range(1, errores + 1) genera una secuencia del 1 al numero indicado (inclusive)
for i in range(1, errores + 1):
    # En cada iteración se imprime un mensaje de error simulado con el número de error
    # Utilizamos f-string para insertar dinamicamente el valor de 'i' en el texto
    print(f"[ERROR {i}] Fallo detectado en el sistema de base de datos.")