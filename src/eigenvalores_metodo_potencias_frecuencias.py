import numpy as np
import random

def power_method(A, tol=1e-6, max_iter=1000):
    """Método de potencias para encontrar el mayor autovalor y autovector de A."""
    n = len(A)
    x = np.random.rand(n)
    
    for _ in range(max_iter):
        Ax = np.dot(A, x)
        norm = np.linalg.norm(Ax)
        x = Ax / norm
        lambda_ = np.dot(x.T, np.dot(A, x))
        if np.linalg.norm(np.dot(A, x) - lambda_ * x) < tol:
            break
    return lambda_, x

def find_frequencies(K, M):
    M_inv = np.linalg.inv(M)
    A = np.dot(K, M_inv)
    frequencies = []
    for _ in range(len(K)):
        lambda_, v = power_method(A)
        frequencies.append(np.sqrt(lambda_))
        A = A - lambda_ * np.outer(v, v)
    
    return sorted(frequencies)

# Definir matrices del Ejemplo 1
M1 = np.array([[1, 0], [0, 1]])
K1 = np.array([[80, -30], [-30, 80]])

# Definir matrices del Ejemplo 2
M2 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
K2 = np.array([[300, -200, 0], [-200, 500, -300], [0, -300, 700]])

# Calculamos las frecuencias naturales
freqs1 = find_frequencies(K1, M1)
freqs2 = find_frequencies(K2, M2)

print("Frecuencias naturales (Ejemplo 1):", freqs1)
print("Frecuencias naturales (Ejemplo 2):", freqs2)