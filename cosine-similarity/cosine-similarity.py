import numpy as np

def _norm(a: list) -> float:
    norm = 0
    for i in range(len(a)):
        norm += a[i]*a[i]
    return np.sqrt(norm)
        
    

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    norma = _norm(a)
    normb = _norm(b)
    return np.dot(a,b)/(norma*normb) if norma and normb else 0.0
    pass