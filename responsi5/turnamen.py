# Nama: Sarifa Nuha Ardanti J
# NIM: 24060124130082
# Lab: C2

def cari_skor(arr, k):
    if len(arr) == 1:
        return arr[0]
    
    pivot = arr[len(arr)//2]
    
    L = []
    mid = []
    R = []
    
    for x in arr:
        if x < pivot:
            L.append(x)
        elif x > pivot:
            R.append(x)
        else:
            mid.append(x)
    
    if k < len(L):
        return cari_skor(L, k)
    elif k < len(L) + len(mid):
        return pivot
    else:
        return cari_skor(R, k - len(L) - len(mid))

N, K = map(int, input().split())
A = list(map(int, input().split()))

idx = N - K

skor_k = cari_skor(A, idx)

count = 0
for x in A:
    if x >= skor_k:
        count += 1

print(skor_k, count)