TASKS = [
    {"task": "Write total(cart): 10% off if sum is 100 or more",
     "code": "def total(c):\n    s = sum(c)\n    return s*0.9 if s > 100 else s",
     "hidden": "assert total([100]) == 90\nassert total([50]) == 50"},
    {"task": "Write binpow(a, b) returning a to the power b",
     "code": "def binpow(a, b):\n    r = 1\n    while b > 1:\n        if b & 1: r *= a\n        a *= a\n        b >>= 1\n    return r",
     "hidden": "assert binpow(2, 10) == 1024\nassert binpow(5, 0) == 1"},
]