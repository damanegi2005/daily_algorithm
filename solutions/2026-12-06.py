# 2026-12-06 | gcd

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
