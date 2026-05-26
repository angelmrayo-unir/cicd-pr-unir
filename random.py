import random

print("Generador de números aleatorios entre el 1 y el 100)")
print("-" * 45)

while True:
    # Genera un número entero aleatorio entre 1 y 100 (ambos incluidos)
    numero = random.randint(1, 100)
    
    # Imprime el número en pantalla
    print(f"Número generado: {numero}")
    
    # Pausa la ejecución hasta que el usuario decida continuar o salir
    continuar = input("Presiona Enter para generar otro (o escribe 'q' para salir): ")
    
    if continuar.lower() == 'q':
        print("¡Programa terminado, puedes cerrar la ventana!")
        break