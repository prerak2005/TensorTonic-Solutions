import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    a = np.array(x)
    b = np.array(y)
    c = np.subtract(a,b)
    d = np.square(c)
    e = np.sum(d)
    s = np.sqrt(e)

    return s

    
    

    