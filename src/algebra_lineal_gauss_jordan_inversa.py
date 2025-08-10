def gauss_jordan_inversa(A):
    n = len(A)
    if any(len(row) != n for row in A):
        raise ValueError("La matriz debe ser cuadrada")
    
    # Matriz aumentada
    identidad = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    aumentada = [A[i] + identidad[i] for i in range(n)]
    
    # Eliminación Gauss-Jordan
    for i in range(n):
        # Pivoteo parcial: buscar el mayor elemento en la columna i a partir de la fila i
        max_row = max(range(i, n), key=lambda r: abs(aumentada[r][i]))
        if abs(aumentada[max_row][i]) < 1e-15:
            raise ValueError("La matriz no es invertible (pivote ~0 tras pivoteo parcial).")
        if max_row != i:
            aumentada[i], aumentada[max_row] = aumentada[max_row], aumentada[i]

        # Hacer el pivote 1 
        pivote = aumentada[i][i]
        
        for j in range(2 * n):
            aumentada[i][j] /= pivote
        
        # Hacer ceros en la columna del pivote
        for k in range(n):
            if k != i:
                factor = aumentada[k][i]
                for j in range(2 * n):
                    aumentada[k][j] -= factor * aumentada[i][j]
    
    # Extraer la inversa
    inversa = [fila[n:] for fila in aumentada]
    return inversa

A = [[2, 1, -3],
     [-1, 3, 2],
     [3, 1, -3]]

try:
    A_inv = gauss_jordan_inversa(A)
    print("La inversa de la matriz A es:")
    for fila in A_inv:
        print(fila)
except ValueError as e:
    print(e)