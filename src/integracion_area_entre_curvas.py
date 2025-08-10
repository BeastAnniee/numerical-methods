import matplotlib.pyplot as plt
import numpy as np
import sys

# Definición de las funciones
def f(x):
    return 10 * np.sin(0.2 * x)

def g(x):
    return np.sqrt(x)

# Función para graficar las curvas
def graf(a, b):
    x = np.linspace(a, b, 300)
    y1 = f(x)
    y2 = g(x)

    plt.plot(x, y1, 'k--', label="f(x) = 10sin(0.2x)")
    plt.plot(x, y2, 'r-', label="g(x) = sqrt(x)")
    plt.fill_between(x, y1, y2, where=(y1 > y2), interpolate=True, color='blue', alpha=0.3, label="Área entre curvas")
    plt.fill_between(x, y1, y2, where=(y1 < y2), interpolate=True, color='green', alpha=0.3)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend(loc='upper right', fontsize='small')
    plt.title("Área entre curvas")
    plt.grid(color="blue", linestyle=":", linewidth=0.5)
    plt.show()

res = 0
seguir = "si"

while seguir == "si":
    print("¿Qué método deseas usar?")
    print("1. Simpson 1/3\n2. Simpson 3/8\n3. Trapecios")
    metodo = int(input("---->"))

    if metodo not in [1, 2, 3]:
        print("Elige una opción válida (1-3).")
        sys.exit()

    # Puntos de intersección
    a = float(input("\nPunto de intersección inferior: "))
    b = float(input("Punto de intersección superior: "))

    # Definición de la función para el área entre curvas
    def area(x):
        return abs(f(x) - g(x))

    if metodo == 1:  # Simpson 1/3
        print("\nMétodo Simpson 1/3")
        n = int(input("Número de intervalos (PAR): "))
        if (n % 2) != 0:
            print("Error: Debe ser un número par.")
            sys.exit()

        h = (b - a) / n
        x = a
        suma = area(a) + area(b)

        for i in range(1, n):
            x += h
            suma += 4 * area(x) if i % 2 != 0 else 2 * area(x)

        I = (h / 3) * suma

    elif metodo == 2:  # Simpson 3/8
        print("\nMétodo Simpson 3/8")
        n = int(input("Número de intervalos (MÚLTIPLO DE 3): "))
        if n % 3 != 0:
            print("Error: Debe ser múltiplo de 3.")
            sys.exit()

        h = (b - a) / n
        x = a
        suma = area(a) + area(b)

        for i in range(1, n):
            x += h
            suma += 3 * area(x) if i % 3 != 0 else 2 * area(x)

        I = (3 * h / 8) * suma

    else:  # Trapecios
        print("\nMétodo de Trapecios")
        n = int(input("Número de trapecios: "))
        h = (b - a) / n
        x = a
        suma = (area(a) + area(b)) / 2

        for _ in range(1, n):
            x += h
            suma += area(x)

        I = h * suma

    graf(a, b)
    print(f"Área calculada: {I:.6f}")
    res += I

    seguir = input("\n¿Quieres volver a integrar? (si/no): ").lower()
    print("")

print(f"Área total acumulada: {res:.6f}")