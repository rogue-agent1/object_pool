#!/usr/bin/env python3
"""Object Pool — reusable object allocation with bounded capacity."""
import threading

class ObjectPool:
    def __init__(self, factory, max_size=10):
        self.factory = factory; self.max_size = max_size
        self.pool = []; self.in_use = 0; self.lock = threading.Lock()
    def acquire(self):
        with self.lock:
            if self.pool: self.in_use += 1; return self.pool.pop()
            if self.in_use < self.max_size: self.in_use += 1; return self.factory()
            raise RuntimeError("Pool exhausted")
    def release(self, obj):
        with self.lock: self.pool.append(obj); self.in_use -= 1
    def __enter__(self): self._obj = self.acquire(); return self._obj
    def __exit__(self, *a): self.release(self._obj)
    def stats(self): return {"available": len(self.pool), "in_use": self.in_use, "max": self.max_size}

if __name__ == "__main__":
    pool = ObjectPool(lambda: {"conn": "new"}, max_size=3)
    c1 = pool.acquire(); c2 = pool.acquire()
    print(f"Stats: {pool.stats()}")
    pool.release(c1); print(f"After release: {pool.stats()}")
