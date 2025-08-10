import numpy as np
import matplotlib.pyplot as plt

# Metodo de Integración por Trapecios: 
def mi_trapecios(f, a, b, n):
    h = (b - a) / n
    integral = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        integral += f(a + i * h)
    integral *= h
    return integral

if __name__ == "__main__":

    # Datos: 
    def f(x):
        return 1/(np.sqrt(2*np.pi)) * np.exp(-x**2/2)
    a = -1
    b = 1
    n = int(input("Ingrese el número de intervalos:"))

    # Calculo: 
    resultado = mi_trapecios(f, a, b, n)
    
    # Impresión:
    print("--"*15)
    print("MÉTODO DE INTEGRACIÓN POR TRAPECIOS")
    print(f"\nResultado aproximado: {resultado}\n")
    print("--"*15)
     
    # Graficación:
    x = np.linspace(a, b, 500)
    y = f(x)
    x_trapecios = np.linspace(a, b, n + 1)
    y_trapecios = [f(xi) for xi in x_trapecios]

    # Función:
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label=r"$f(x) = \frac{1}{\sqrt{2\pi}} e^{-\frac{x^2}{2}}$", color="orange")
    plt.fill_between(x_trapecios, 0, y_trapecios, alpha=0.3, color="purple", label="Área por trapecios")

    # Segmentos de los trapecios
    for i in range(len(x_trapecios) - 1):
        plt.plot([x_trapecios[i], x_trapecios[i]], [0, y_trapecios[i]], color="purple", linestyle="dashed", linewidth=1)
        plt.plot([x_trapecios[i], x_trapecios[i + 1]], [y_trapecios[i], y_trapecios[i + 1]], color="purple")

    # Títulos y etiquetas
    plt.title("Método de Trapecios", fontsize=16)
    plt.xlabel("x", fontsize=12)
    plt.ylabel("f(x)", fontsize=12)
    plt.axhline(0, color="black", linewidth=0.8, linestyle="--")
    plt.legend(fontsize=12)
    plt.grid(alpha=0.3)

    plt.text(-0.5, 0.12, f"Área aproximada: {resultado:.6f}", fontsize=12, bbox=dict(facecolor='white', alpha=0.7))

    plt.show()