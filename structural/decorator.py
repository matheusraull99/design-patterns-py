from functools import wraps
import time

def timer(fn):
    @wraps(fn)
    def wrapper(*a, **kw):
        t = time.perf_counter()
        r = fn(*a, **kw)
        print(f"  [Timer] {fn.__name__}: {(time.perf_counter()-t)*1000:.2f}ms")
        return r
    return wrapper

def cache(fn):
    store = {}
    @wraps(fn)
    def wrapper(*a):
        if a not in store:
            store[a] = fn(*a)
        return store[a]
    return wrapper
