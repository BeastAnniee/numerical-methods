import numpy as np

def qr_method(A, tol=1e-8, max_iter=1000):
    """Método QR para encontrar los autovalores (frecuencias naturales)."""
    n = len(A)
    A_copy = np.array(A, dtype=float)
    
    for _ in range(max_iter):
        Q, R = np.linalg.qr(A_copy)  # Descomposición QR
        A_copy = np.dot(R, Q)  # Nueva matriz A después de la iteración
        
        # Criterio de convergencia
        if np.allclose(A_copy, np.diag(np.diagonal(A_copy)), atol=tol):
            break
    
    # Los autovalores están en la diagonal de la matriz resultante
    return np.diagonal(A_copy)

def find_frequencies(K, M):
    """Encuentra las frecuencias naturales usando el método QR."""
    # Calculamos la matriz A = K * M^(-1)
    M_inv = np.linalg.inv(M)
    A = np.dot(K, M_inv)
    
    # Encontramos los autovalores (omega^2) usando el método QR
    eigenvalues = qr_method(A)
    
    # Las frecuencias naturales son la raíz cuadrada de los autovalores
    frequencies_rad = np.sqrt(eigenvalues)
    
    # Convertir las frecuencias de radianes por segundo a Hertz
    frequencies_hz = frequencies_rad / (2 * np.pi)
    
    return sorted(frequencies_hz)

# Definir matrices del Ejemplo 1
M1 = np.array([[1, 0], [0, 1]])  # Masa en kg
K1 = np.array([[80, -30], [-30, 80]])  # Rigidez en N/m

# Definir matrices del Ejemplo 2
M2 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])  # Masa en kg
K2 = np.array([[300, -200, 0], [-200, 500, -300], [0, -300, 700]])  # Rigidez en N/m

# Calculamos las frecuencias naturales para ambos ejemplos
freqs1 = find_frequencies(K1, M1)
freqs2 = find_frequencies(K2, M2)

# Mostrar las frecuencias en Hz
print("Frecuencias naturales (Ejemplo 1):", freqs1)
print("Frecuencias naturales (Ejemplo 2):", freqs2)