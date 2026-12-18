# 2026-12-18 | gcd

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
