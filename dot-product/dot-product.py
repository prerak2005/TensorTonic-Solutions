import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    # a = np.array(x)
    # b = np.array(y)

    # return np.dot(a,b)
    sum = 0
    for i in range(len(x)):
        sum = sum + x[i]*y[i]

    return sum