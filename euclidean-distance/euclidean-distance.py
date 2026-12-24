import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    sum = 0
    for i in range(len(x)):
        # print((x[i]-y[i])**2)
        sum = sum + (x[i]-y[i])**2
        s = np.sqrt(sum)
    
    return s
    

    