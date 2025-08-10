# Determine el potencial eléctrico de una región uniforme en los intervalos 
# [0,2], [4,6]. Mientras que en el intervalo [2,4] la permitividad del campo 
# eléctrico cambia exponencialmente con la posición:
import numpy as np
import matplotlib.pyplot as plt

# Constantes
Q = -1.6e-19  # C
k = 0.5
epsilon_0 = 8.85e-12  # C^2/(N·m^2)
r = 0.3  # m

# Ecuación del campo eléctrico
def E(x):
    x = np.array(x)  # Manejamos x como arreglo de NumPy
    E_val = np.zeros_like(x, dtype=float)

    # Intervalo [0,2) y (4,6]
    mask1 = ((0 <= x) & (x < 2)) | ((4 < x) & (x <= 6))
    E_val[mask1] = (Q * x[mask1]) / (4 * np.pi * epsilon_0 * r**2)

    # Intervalo [2,4]
    mask2 = (2 <= x) & (x <= 4)
    E_val[mask2] = Q / (4 * np.pi * epsilon_0 * np.exp(k * x[mask2]) * r**2)

    return E_val

# Método del trapecio
def trapecio(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = f(x)
    return (h / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])

# Método de Simpson 3/8
def simpson_38(f, a, b, n):
    if n % 3 != 0:
        n += 3 - (n % 3)  # Ajustar para múltiplo de 3
    h = (b - a) / n
    x = np.linspace(a, b, n+1)
    y = f(x)
    return (3 * h / 8) * (y[0] + 3 * np.sum(y[1:-1:3]) + 3 * np.sum(y[2::3]) + 2 * np.sum(y[3:-1:3]) + y[-1])

# Intervalos
V1 = -trapecio(E, 0, 2, 100)
V2 = -simpson_38(E, 2, 4, 99)
V3 = -trapecio(E, 4, 6, 100)

V_total = V1 + V2 + V3

# Gráfica
x = np.linspace(0, 6, 1000)
E_values = E(x)

plt.figure(figsize=(10, 6))
plt.plot(x, E_values, label='E(x)')
plt.axvline(x=2, color='gray', linestyle='--')
plt.axvline(x=4, color='gray', linestyle='--')

x1 = np.linspace(0, 2, 100)
plt.fill_between(x1, E(x1), color='skyblue', alpha=0.4, label='Trapecio [0,2]')

x2 = np.linspace(2, 4, 99)
plt.fill_between(x2, E(x2), color='lightgreen', alpha=0.4, label='Simpson 3/8 [2,4]')

x3 = np.linspace(4, 6, 100)
plt.fill_between(x3, E(x3), color='salmon', alpha=0.4, label='Trapecio [4,6]')

plt.xlabel('x (m)')
plt.ylabel('E(x) (N/C)')
plt.title('Campo Eléctrico E(x)')
plt.grid()
plt.legend()
plt.show()

# Resultados
print(f'Potencial eléctrico en [0,2]: {V1:.3e} V')
print(f'Potencial eléctrico en [2,4]: {V2:.3e} V')
print(f'Potencial eléctrico en [4,6]: {V3:.3e} V')
print(f'Potencial eléctrico total: {V_total:.3e} V')