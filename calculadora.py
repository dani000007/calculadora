# -------------------------------
# CALCULADORA CON VALIDACIONES
# Autor: Dani
# -------------------------------

def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División normal")
    print("5. División entera")
    print("6. Potencia")
    print("7. Resto de división")
    print("0. Salir")

# Bucle principal del programa
while True:
    mostrar_menu()
    
    opcion = input("Elige una operación (0-7): ")

    # Verifica que la opción sea un número y esté en rango
    if not opcion.isdigit() or int(opcion) not in range(0, 8):
        print("❌ Opción inválida. Introduce un número entre 0 y 7.")
        continue

    opcion = int(opcion)

    # Salir del programa
    if opcion == 0:
        print("👋 Gracias por usar la calculadora.")
        break

    # Pedir los números
    try:
        num1 = float(input("Introduce el primer número: "))
        num2 = float(input("Introduce el segundo número: "))
    except ValueError:
        print("❌ Error: Debes introducir números válidos.")
        continue

    # Evitar división por cero en las operaciones donde aplica
    if opcion in [4, 5, 7] and num2 == 0:
        print("⚠️ Error: No se puede dividir entre cero. Elige otro número.")
        continue

    # Realizar la operación seleccionada
    if opcion == 1:
        resultado = num1 + num2
        operacion = "suma"
    elif opcion == 2:
        resultado = num1 - num2
        operacion = "resta"
    elif opcion == 3:
        resultado = num1 * num2
        operacion = "multiplicación"
    elif opcion == 4:
        resultado = num1 / num2
        operacion = "división normal"
    elif opcion == 5:
        resultado = num1 // num2
        operacion = "división entera"
    elif opcion == 6:
        resultado = num1 ** num2
        operacion = "potencia"
    elif opcion == 7:
        resultado = num1 % num2
        operacion = "resto de división"

    # Mostrar el resultado
    print(f"✅ El resultado de la {operacion} es: {resultado}")

    # Preguntar si desea continuar
    continuar = input("¿Deseas realizar otra operación? (s/n): ").lower()
    if continuar != "s":
        print("👋 Fin del programa. ¡Hasta pronto!")
        break
