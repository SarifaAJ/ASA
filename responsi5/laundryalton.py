N, M = map(int, input().split())
F = list(map(int, input().split()))

jml_kamar = [0] * N
jml_kamar[0] = F[0]

for i in range(1, N):
    jml_kamar[i] = jml_kamar[i-1] + F[i]

def cari_lantai(x):
    L, R = 0, N - 1
    while L <= R:
        mid = (L + R) // 2
        
        if jml_kamar[mid] >= x:
            R = mid - 1
        else:
            L = mid + 1
    
    return L  

hasil = []
counter = 0

while counter < M:
    baris = input()
    if not baris: 
        break
    
    numbers = list(map(int, baris.split()))
    
    for X in numbers:
        if counter >= M:
            break
            
        index = cari_lantai(X)
        
        if index == 0:
            kamar = X
        else:
            kamar = X - jml_kamar[index - 1]
        
        hasil.append(f"{index + 1} {kamar}")
        counter += 1

print("\n".join(hasil))