def main():
    N, M, X = map(int, input().split())
    
    mobil = []
    for _ in range(N):
        P, V, C = map(int, input().split())
        mobil.append((P, V, C))
    
    minBiaya = float('inf')
    
    for i in range(1 << N):
        Pi = 0
        Vi = 0
        Ci = 0 
        
        for j in range(N):
            if i & (1 << j):
                Pi += mobil[j][0]
                Vi += mobil[j][1]
                Ci += mobil[j][2]  
                
        if Pi >= M and Vi >= X:
            minBiaya = min(minBiaya, Ci)  
            
            
    if minBiaya == float('inf'):
        print(-1)
    else:
        print(minBiaya)

main()