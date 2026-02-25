import numpy as np

def matrix_transpose(matrix):
    """
    Computes the transpose manually by swapping elements at (i, j) to (j, i).
    """
    # 1. Get the original dimensions (N rows, M columns)
    n = len(matrix)
    m = len(matrix[0])
    
    # 2. Check the data type of the first element (int or float)
    val_type = type(matrix[0][0])
    
    # 3. Pre-allocate a new NumPy array of shape (M, N) 
    transposed = np.zeros((m, n), dtype=val_type)
    
    # 4. Use manual indexing with loops to swap the elements
    for i in range(n):
        for j in range(m):
            transposed[j, i] = matrix[i][j]
            
    return transposed