# Método de intervalos desiguales  

import numpy as np
import matplotlib.pyplot as plt

# Función
def f(x):
    return 1/(x**2-1)

# Metodo de Integración por Trapecios: 
def mi_trapecios(f, a, b, n):
    #x = np.linspace(a,b,n+1)
    #y = f(x)
    h = (b - a) / n
    integral = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        xi = a + i * h
        fi = f(xi)
        # Sumar solo si el valor es finito; evitar duplicación
        if np.isfinite(fi):
            integral += fi
    integral *= h
    return integral
    #return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y(-1))

#Intervalos
a1 = 0
b1 = 0.99999999
a2 = 1.00000001
b2 = 3
n = 50

# Validaciones básicas
if not (b1 > a1 and b2 > a2):
    raise ValueError("Los límites de integración deben cumplir b > a en ambos intervalos")
if n <= 0:
    raise ValueError("El número de subintervalos n debe ser positivo")

inte = mi_trapecios(f, a1, b1, n) + mi_trapecios(f, a2, b2, n)
print (inte)

#graf 
x1 = np.linspace(a1, b1, 500)
x2 = np.linspace(a2, b2, 500)
y1 = f(x1)
y2 = f(x2)
x_trapecios1 = np.linspace(a1, b1, n + 1)
x_trapecios2 = np.linspace(a2, b2, n + 1)
y_trapecios1 = [f(xi) for xi in x_trapecios1]
y_trapecios2 = [f(xi) for xi in x_trapecios2]

# Función:
plt.figure(figsize=(8, 5))

#Primer intervalo
plt.plot(x1, y1, label=r"$f(x) = \frac{1}{x^2-1}$", color="orange")
plt.fill_between(x_trapecios1, 0, y_trapecios1, alpha=0.3, color="purple", label="Área por trapecios")

#Segundo intervalo
plt.plot(x2, y2, label=r"$f(x) = \frac{1}{x^2-1}$", color="orange")
plt.fill_between(x_trapecios2, 0, y_trapecios2, alpha=0.3, color="purple", label="Área por trapecios")

# Segmentos de los trapecios para el primer intervalo
for i in range(len(x_trapecios1) - 1):
    plt.plot([x_trapecios1[i], x_trapecios1[i]], [0, y_trapecios1[i]], color="purple", linestyle="dashed", linewidth=1)
    plt.plot([x_trapecios1[i], x_trapecios1[i + 1]], [y_trapecios1[i], y_trapecios1[i + 1]], color="purple")

# Segmentos de los trapecios para el segundo intervalo
for i in range(len(x_trapecios2) - 1):
    plt.plot([x_trapecios2[i], x_trapecios2[i]], [0, y_trapecios2[i]], color="blue", linestyle="dashed", linewidth=1)
    plt.plot([x_trapecios2[i], x_trapecios2[i + 1]], [y_trapecios2[i], y_trapecios2[i + 1]], color="blue")


# Títulos y etiquetas
plt.title("Método de Trapecios", fontsize=16)
plt.xlabel("x", fontsize=12)
plt.ylabel("f(x)", fontsize=12)
plt.axhline(0, color="black", linewidth=0.8, linestyle="--")
plt.legend(fontsize=12)
plt.grid(alpha=0.3)

plt.text(-0.5, 0.12, f"Área aproximada: {inte:.6f}", fontsize=12, bbox=dict(facecolor='white', alpha=0.7))

plt.show()