# 2026-12-16 | prefix_sum

def prefix_sum(a):
    result = [0]
    for x in a: result.append(result[-1] + x)
    return result
