def sieve(n):
    prima = [True] * (n + 1)
    p = 2

    while p * p <= n:
        if prima[p]:
            for i in range(p * p, n + 1, p):
                prima[i] = False
        p += 1
    
    return prima 

def solve():
    Q = int(input())
    res = []
    kanan = 0
    
    for _ in range(Q):
        L, R = map(int, input().split())
        res.append((L, R))
        if R > kanan:
            kanan = R
    
    is_prima = sieve(kanan)
    
    if Q == 1:
        L, R = res[0]
        bilSurge = []
        
        for num in range(L, R + 1):
            if num == 1 or (num > 1 and is_prima[num]):
                bilSurge.append(num)
        
        print(len(bilSurge))
        print(' '.join(map(str, bilSurge)))
    
    else:
        for L, R in res:
            count = 0
            for num in range(L, R + 1):
                if num == 1 or (num > 1 and is_prima[num]):
                    count += 1
            print(count)

solve()