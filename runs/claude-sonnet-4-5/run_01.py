
import math

def solve(n, k, d):
    # f(i) = d*i^2 + (2k - d)*i - k*n - d*(n^2 - n)//2
    
    def f(i):
        return d*i*i + (2*k - d)*i - k*n - d*(n*n - n)//2
    
    # Coefficients for the quadratic
    a = d
    b = 2*k - d
    c = -k*n - d*(n*n - n)//2
    
    # Discriminant
    delta = b*b - 4*a*c
    
    candidates = set()
    
    if delta >= 0:
        # Roots exist
        sqrt_delta = math.sqrt(delta)
        
        r1 = (-b - sqrt_delta) / (2*a)
        r2 = (-b + sqrt_delta) / (2*a)
        
        # Add integers around r1
        for offset in range(-1, 3):
            i = math.floor(r1) + offset
            if 1 <= i <= n-1:
                candidates.add(i)
        
        # Add integers around r2
        for offset in range(-1, 3):
            i = math.floor(r2) + offset
            if 1 <= i <= n-1:
                candidates.add(i)
    
    # Add integers around the vertex
    vertex = -b / (2*a)
    for offset in range(-1, 3):
        i = math.floor(vertex) + offset
        if 1 <= i <= n-1:
            candidates.add(i)
    
    # Add boundary points
    candidates.add(1)
    candidates.add(n-1)
    
    # Compute f(i) for each candidate
    min_abs_f = min(abs(f(i)) for i in candidates)
    
    # Find all i that achieve min_abs_f
    best_indices = sorted([i for i in candidates if abs(f(i)) == min_abs_f])
    
    return min_abs_f, len(best_indices), best_indices[0]

# Read input
t = int(input())
for _ in range(t):
    n, k, d = map(int, input().split())
    umin, cnt, i0 = solve(n, k, d)
    print(umin, cnt, i0)
