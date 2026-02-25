import numpy as np

def sigmoid(z):
    """
    Computes the sigmoid of z, automatically handling Python lists.
    """
    # 1. Convert the input to a NumPy array to allow element-wise math
    z_array = np.array(z, dtype=float)
    
    # 2. Compute the sigmoid
    return 1.0 / (1.0 + np.exp(-z_array))