import random
def loop(n=1000):
    for i in range(n): yield 0x100,i%4!=3
def correlated(n=1000,seed=42):
    r=random.Random(seed)
    for _ in range(n//2):
        t=bool(r.getrandbits(1))
        yield 0x100,t
        yield 0x104,not t
def random_trace(n=1000,seed=42):
    r=random.Random(seed)
    for _ in range(n): yield 0x100,bool(r.getrandbits(1))
