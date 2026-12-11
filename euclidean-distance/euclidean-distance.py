import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    d2 = 0
    for i in range(len(x)):
        d2+=(x[i]-y[i])**2

    return np.sqrt(d2)
        
        
    pass