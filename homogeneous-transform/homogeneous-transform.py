import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # Write code here
    T = np.asarray(T, dtype=float)
    points = np.asarray(points, dtype=float)

    if (points.ndim==1):
        point_h = np.append(points,1.0)
        transformed_h = T @ point_h
        result = transformed_h[:-1]
        return result
    else:
        ones = np.ones((points.shape[0], 1))
        point_h = np.hstack([points, ones])
        transformed_h = point_h @ T.T
        result = transformed_h[:, :-1]
        return result