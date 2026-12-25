import math
import numpy as np

def normalize_3d(v):
    def normalize(vector):
        total = 0.0
        for component in vector:
            total += component * component
        norm = math.sqrt(total)
        if norm == 0:
            return [0.0, 0.0, 0.0]
        unit = []
        for component in vector:
            unit.append(component / norm)
        return unit

    if not isinstance(v[0], list):
        return np.array(normalize(v))
    rows = []
    for vector in v:
        rows.append(normalize(vector))
    return np.array(rows)