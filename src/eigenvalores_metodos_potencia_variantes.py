def power_method(A, tol=1e-6, max_iter=1000):
    n = len(A)
    u = [1] * n  # Vector inicial arbitrario
    lambda_old = 0
    
    for _ in range(max_iter):
        # Multiplicación de matriz por vector
        u_new = [sum(A[i][j] * u[j] for j in range(n)) for i in range(n)]
        
        # Normalización
        lambda_new = max(abs(x) for x in u_new)
        if lambda_new == 0:
            break  # Evita dividir por cero
        u_new = [x / lambda_new for x in u_new]
        
        # Comprobación de convergencia
        if abs(lambda_new - lambda_old) < tol:
            break
        
        u, lambda_old = u_new, lambda_new
    
    return lambda_new, u


def inverse_power_method(A, tol=1e-6, max_iter=1000):
    n = len(A)
    u = [1] * n  # Vector inicial arbitrario
    lambda_old = 0
    
    for _ in range(max_iter):
        # Resolver sistema de ecuaciones A * u_new = u
        u_new = gaussian_elimination(A, u)
        
        # Normalización
        lambda_new = max(abs(x) for x in u_new)
        if lambda_new == 0:
            break
        u_new = [x / lambda_new for x in u_new]
        
        # Comprobación de convergencia
        if abs(lambda_new - lambda_old) < tol:
            break
        
        u, lambda_old = u_new, lambda_new
    
    return 1 / lambda_new, u  # El mínimo valor propio es el inverso de lambda


def shifted_inverse_power_method(A, shift, tol=1e-6, max_iter=1000):
    n = len(A)
    A_shifted = [[A[i][j] - (shift if i == j else 0) for j in range(n)] for i in range(n)]
    return inverse_power_method(A_shifted, tol, max_iter)


def gaussian_elimination(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    
    for i in range(n):
        # Pivoteo parcial: intercambiar filas si el pivote es cero
        if M[i][i] == 0:
            for k in range(i + 1, n):
                if M[k][i] != 0:
                    M[i], M[k] = M[k], M[i]
                    break
        
        pivot = M[i][i]
        if pivot == 0:
            raise ValueError("La matriz es singular o casi singular")
        
        for j in range(i, n + 1):
            M[i][j] /= pivot
        for k in range(i + 1, n):
            factor = M[k][i]
            for j in range(i, n + 1):
                M[k][j] -= factor * M[i][j]
    
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = M[i][-1] - sum(M[i][j] * x[j] for j in range(i + 1, n))
    
    return x


def all_eigenvalues(A, tol=1e-6, max_iter=1000):
    n = len(A)
    A_copy = [row[:] for row in A]  # Copia de la matriz original
    eigenvalues = []
    eigenvectors = []
    
    for _ in range(n):
        eigval, eigvec = power_method(A_copy, tol, max_iter)
        eigenvalues.append(eigval)
        eigenvectors.append(eigvec)
        
        # Deflación de Hotelling
        for i in range(n):
            for j in range(n):
                A_copy[i][j] -= eigval * eigvec[i] * eigvec[j] / sum(eigvec[k]**2 for k in range(n))
    
    return eigenvalues, eigenvectors



# Ejemplo de uso
A = [[2, 0, 0], [0, 3, 0], [0, 0, 5]]
print('\n', "Matriz A:", A, '\n')
eigenvalues, eigenvectors = all_eigenvalues(A)
print("Valores propios:", eigenvalues)
print("Vectores propios:", eigenvectors)

B= [[4, 1, 2], [1, 3, 0], [2, 0, 1]]
print('\n', "Matriz B:", B, '\n')
eigenvalues, eigenvectors = all_eigenvalues(B)
print("Valores propios:", eigenvalues)
print("Vectores propios:", eigenvectors)

C= [[2, 1, 0], [1, 2, 1], [0, 1, 2]]
print('\n', "Matriz C:", C, '\n')
eigenvalues, eigenvectors = all_eigenvalues(C)
print("Valores propios:", eigenvalues)
print("Vectores propios:", eigenvectors)

D= [[-1, 2, 0], [0, -3, 1], [4, 0, -2]]
print('\n', "Matriz D:", D, '\n')
eigenvalues, eigenvectors = all_eigenvalues(D)
print("Valores propios:", eigenvalues)
print("Vectores propios:", eigenvectors)