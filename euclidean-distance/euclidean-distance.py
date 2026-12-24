import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    a = np.array(x)
    b = np.array(y)
    diff = np.subtract(a, b)
    distance = np.sqrt(np.dot(diff, diff))

    return distance

    
    

    