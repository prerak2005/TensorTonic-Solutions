import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    def norm(a):
        # b = np.array(a)
        # sqaured = np.square(b)
        # summed = np.sum(sqaured)
        # result = np.sqrt(summed)
        result = np.sqrt(np.sum(np.square(np.array(a))))
        return result
    v_norm = norm(v)
    w_norm = norm(w)
    if v_norm==0 or w_norm==0:
        return np.nan
    result = np.arccos((np.dot(v,w))/(v_norm*w_norm))

    # cross =  np.cross(v,w)
    # dot = np.dot(v,w)
    # cross_norm = norm(cross)
    # result = np.arctan2(cross_norm, dot)

    return float(result)

    