# A = (x^2+2x)i + (y3-4y)j
# Grad(A) = (2x+2)+(3y^2-4)
# A . Grad(A) = 2x^3+6x^2+4x+3y^5-16y^3+16y

import matplotlib.pyplot as plt
import mpl_toolkits.mplot3d as plt3d
import numpy as np # Las librerías se usaron unicamente en la gráfica de f(x,y)

# Se crea una función que recibe dos pa  rámetros x y y
def f(x,y):
    return 2*x**3+6*x**2+4*x+3*y**5-16*y**3+16*y

# Médodo normal de integración por trapecios 
def mi_trapecios(f, a, b, n):
    h = (b - a) / n
    integral = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        integral += f(a + i * h)
    integral *= h
    return integral

# Método de integración por trapecios doble:
# Se decompone la integral doble en dos integrales simples
def mi_trapecios_doble(f, ax, bx, ay, by, nx, ny):
    def x_integranl(y): # Esta funcion integrará la función f(x, y) respecto a x
        return mi_trapecios(lambda x: f(x, y), ax, bx, nx)
    # Se integra la función x_integranl respecto a y
    return mi_trapecios(x_integranl, ay, by, ny)

# Limites de integración para x
ax, bx = 0, 2
# Limites de integración para y
ay, by = 0, 2
# Número de trapecios para x y y
nx = int(input("Ingrese el número de trapecios para la int de x: \n ---->"))
ny = int(input("Ingrese el número de trapecios para la int de y: \n ---->"))

# Se calcula la integral doble
resultado = mi_trapecios_doble(f, ax, bx, ay, by, nx, ny)
print(f"Resultado de la doble integral: {resultado}")

# Graficación 3D
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

superficie = ax.plot_surface(X, Y, f(X, Y), cmap='viridis', edgecolor='none')#alpha=0.8)
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Superficie de la función f(x, y)')
fig.colorbar(superficie, ax=ax, shrink=0.5, aspect=10)

plt.show()