def calculadora():
    print("Calculadora Simple")
    print("Operaciones: 1. Suma, 2. Resta, 3. Multiplicación, 4. División")
    
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        operacion = input("Elige una operación (1-4): ")
        
        if operacion == "1":
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")
        elif operacion == "2":
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")
        elif operacion == "3":
            resultado = num1 * num2
            print(f"Resultado: {num1} * {num2} = {resultado}")
        elif operacion == "4":
            if num2 != 0:
                resultado = num1 / num2
                print(f"Resultado: {num1} / {num2} = {resultado}")
            else:
                print("Error: No se puede dividir por cero")
        else:
            print("Operación no válida")
    except ValueError:
        print("Error: Ingresa números válidos")

if __name__ == "__main__":
    calculadora()