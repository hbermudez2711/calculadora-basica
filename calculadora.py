# calculadora_simple.py
# Calculadora básica mejorada con validaciones

print("=== CALCULADORA SIMPLE ===")
print()

# Solicitar los números
numero_1 = float(input("Primer número: "))
numero_2 = float(input("Segundo número: "))
operacion = input("Operación (+, -, *, /): ")

print()  # Línea en blanco para mejor presentación

# Realizar la operación según lo que eligió el usuario
if operacion == '+':
    resultado = numero_1 + numero_2
    print(f"Resultado: {numero_1} + {numero_2} = {resultado}")

elif operacion == '-':
    resultado = numero_1 - numero_2
    print(f"Resultado: {numero_1} - {numero_2} = {resultado}")

elif operacion == '*':
    resultado = numero_1 * numero_2
    print(f"Resultado: {numero_1} * {numero_2} = {resultado}")

elif operacion == '/':
    # Verificar que no se divida por cero
    if numero_2 != 0:  # ← CORREGIDO: antes decía 'b'
        resultado = numero_1 / numero_2
        print(f"Resultado: {numero_1} / {numero_2} = {resultado}")
    else:
        print("❌ Error: No se puede dividir por cero")

else:
    print("❌ Operación no válida. Usa: +, -, *, /")