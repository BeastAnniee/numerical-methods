import numpy as np

def power_method(A, tol=1e-9, max_iter=5000):
    n = len(A)
    x = [1] * n
    lambda_old = 0

    for _ in range(max_iter):
        # Multiply A * x
        x_new = [sum(A[i][j] * x[j] for j in range(n)) for i in range(n)]
        # Normalize x_new
        norm = max(abs(val) for val in x_new)
        x_new = [val / norm for val in x_new]
        # Estimate eigenvalue
        lambda_new = sum(x_new[i] * sum(A[i][j] * x_new[j] for j in range(n)) for i in range(n))
        # Check for convergence
        if abs(lambda_new - lambda_old) < tol:
            return lambda_new
        lambda_old = lambda_new
        x = x_new

    raise Exception("Power method did not converge")

def inverse_power_method(A, tol=1e-9, max_iter=1000):
    n = len(A)
    x = [1] * n
    lambda_old = 0

    for _ in range(max_iter):
        # Solve A * y = x (Gaussian elimination)
        y = gaussian_elimination(A, x)
        # Normalize y
        norm = max(abs(val) for val in y)
        y = [val / norm for val in y]
        # Estimate eigenvalue
        lambda_new = sum(y[i] * sum(A[i][j] * y[j] for j in range(n)) for i in range(n))
        # Check for convergence
        if abs(lambda_new - lambda_old) < tol:
            return lambda_new  # Devuelve directamente el valor propio más pequeño
        lambda_old = lambda_new
        x = y

    raise Exception("Inverse power method did not converge")

def shifted_inverse_power_method(A, shift, tol=1e-9, max_iter=1000):
    n = len(A)
    x = [1] * n
    lambda_old = 0

    # Shifted matrix B = A - shift * I + epsilon * I
    epsilon = 1e-10  # Pequeña constante para evitar singularidad
    B = [[A[i][j] - (shift if i == j else 0) + (epsilon if i == j else 0) for j in range(n)] for i in range(n)]

    for _ in range(max_iter):
        # Solve B * y = x (Gaussian elimination)
        y = gaussian_elimination(B, x)
        # Normalize y
        norm = max(abs(val) for val in y)
        y = [val / norm for val in y]
        # Estimate eigenvalue
        lambda_new = sum(y[i] * sum(A[i][j] * y[j] for j in range(n)) for i in range(n))
        # Check for convergence
        if abs(lambda_new - lambda_old) < tol:
            return lambda_new
        lambda_old = lambda_new
        x = y

    raise Exception("Shifted inverse power method did not converge")

def gaussian_elimination(A, b):
    n = len(A)
    # Augmented matrix
    M = [A[i] + [b[i]] for i in range(n)]

    # Forward elimination
    for i in range(n):
        # Pivoteo parcial: buscar el mayor elemento en la columna i
        max_row = max(range(i, n), key=lambda k: abs(M[k][i]))
        if M[max_row][i] == 0:
            raise ValueError("Matrix is singular or nearly singular")
        # Intercambiar filas si es necesario
        if max_row != i:
            M[i], M[max_row] = M[max_row], M[i]

        # Hacer que el elemento diagonal sea 1
        diag = M[i][i]
        for j in range(i, n + 1):
            M[i][j] /= diag

        # Eliminar los elementos debajo del pivote
        for k in range(i + 1, n):
            factor = M[k][i]
            for j in range(i, n + 1):
                M[k][j] -= factor * M[i][j]

    # Back substitution
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))

    return x

def all_eigenvalues(A):
    return np.linalg.eigvals(A)

#Impresion de los resultados
if __name__ == "__main__":
    A = [
        [2, 0, 0],
        [0, 3, 0],
        [0, 0, 5]
    ]
    B = [
        [4, 1, 2],
        [1, 3, 0],
        [2, 0, 1]
    ]
    C = [
        [2, 1, 0],
        [1, 2, 1],
        [0, 1, 2]
    ]
    D = [
        [-1, 2, 0],
        [0, -3, 1],
        [4, 0, -2]
    ]
    print('---'*10)
    print('\n', "Matriz A:", A, '\n')
    print("Mayor eigenvalor (Power Method):", power_method(A))
    print("Menor eigenvalor (Inverse Power Method):", inverse_power_method(A))
    print("Eigenvalor mas cercano a (Shifted Inverse Power Method):", shifted_inverse_power_method(A, shift=1))
    print("Todos los eigenvalores (using numpy):", all_eigenvalues(A))
    print('---'*10)
    print('\n', "Matriz B:", B, '\n')
    print("Mayor eigenvalor (Power Method):", power_method(B))
    print("Menor eigenvalor (Inverse Power Method):", inverse_power_method(B))
    print("Eigenvalor mas cercano a (Shifted Inverse Power Method):", shifted_inverse_power_method(B, shift=1))
    print("Todos los eigenvalores (using numpy):", all_eigenvalues(B))
    print('---'*10)
    print('\n', "Matriz C:", C, '\n')
    print("Mayor eigenvalor (Power Method):", power_method(C))
    print("Menor eigenvalor (Inverse Power Method):", inverse_power_method(C))
    print("Eigenvalor mas cercano a (Shifted Inverse Power Method):", shifted_inverse_power_method(C, shift=1))
    print("Todos los eigenvalores (using numpy):", all_eigenvalues(C))
    print('---'*10)
    print('\n', "Matriz D:", D, '\n')
    #print("Mayor eigenvalor (Power Method):", power_method(D))
    print("Menor eigenvalor (Inverse Power Method):", inverse_power_method(D))
    print("Eigenvalor mas cercano a (Shifted Inverse Power Method):", shifted_inverse_power_method(D, shift=1))
    print("Todos los eigenvalores (using numpy):", all_eigenvalues(D))
    print('---'*10)