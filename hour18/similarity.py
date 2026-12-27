from math import hypot, fsum, isfinite

def vector(v):
    if not isinstance(v, (tuple, list)) or not v:
        raise ValueError("Need coordinates")
    for x in v:
        if type(x) not in (int, float) or not isfinite(x):
            raise ValueError("Need finite numbers")
    return v

def dot(x, y):
    pairs = zip(vector(x), vector(y), strict=True)
    return fsum(a*b for a, b in pairs)

def norm(x):
    return hypot(*vector(x))

def cosine(x, y):
    nx, ny = norm(x), norm(y)
    if len(x) != len(y):
        raise ValueError("Different dimensions")
    if not isfinite(nx) or not isfinite(ny):
        raise ValueError("Rescale input")
    if not nx or not ny:
        return 0.0
    return dot([a/nx for a in x], [b/ny for b in y])

if __name__ == "__main__":
    q = (1, 1, 0)
    for v in [(1, 1, 0), (1, 0, 1), (0, 0, 1)]:
        print(v, dot(q, v), round(cosine(q, v), 4))
