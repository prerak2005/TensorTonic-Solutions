import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:

    points = np.asarray(points, dtype=float)

    if points.ndim == 1:
        x, y = points[0:2]

        points[0] = x*np.cos(theta) - y*np.sin(theta)
        points[1] = x*np.sin(theta) + y*np.cos(theta)

    else:
        for i in range(len(points)):
            x, y = points[i][0:2]

            points[i][0] = x*np.cos(theta) - y*np.sin(theta)
            points[i][1] = x*np.sin(theta) + y*np.cos(theta)

    return points