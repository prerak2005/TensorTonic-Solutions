import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    # Write code here
    points = np.asarray(points,dtype=float)
    if points.ndim == 1:
        x,y = points[0:2]
        points[0] = (x*np.cos(theta))-(y*np.sin(theta))
        points[1] = (x*np.sin(theta))+(y*np.cos(theta))
    else:
        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]
            points[i][0] = (x*np.cos(theta))-(y*np.sin(theta))
            points[i][1] = (x*np.sin(theta))+(y*np.cos(theta))
            points[i,2] = points[i,2]
    return points