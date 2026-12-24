import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    a = np.array(x)
    b = np.array(y)
    distance = np.linalg.norm(a - b)

    return distance

    
    

    