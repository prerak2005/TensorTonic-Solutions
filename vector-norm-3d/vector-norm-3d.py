import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    a = np.array(v)
    
    # 1. Square each element (not matrix multiplication)
    squared = np.square(a)
    
    # 2. Sum along the last axis (works for both 1D single vectors and 2D batches)
    summed = np.sum(squared, axis=-1)
    
    # 3. Take the square root to get the Euclidean norm
    result = np.sqrt(summed)
    
    # Convert 0D NumPy scalar to a standard Python float if input was 1D
    return float(result) if result.ndim == 0 else result