N = int(input())
A = list(map(int, input().split()))

jumlah_maks = -10**18
subarray = 0

awal = 0
L = 0
R = 0

for i in range(N):

    if subarray + A[i] < A[i]:
        subarray = A[i]
        awal = i
    else:
        subarray += A[i]

    panjang = i - awal + 1
    terbaik = R - L + 1

    if (subarray > jumlah_maks or
       (subarray == jumlah_maks and panjang > terbaik) or
       (subarray == jumlah_maks and panjang == terbaik and awal < L)):
        
        jumlah_maks = subarray
        L = awal
        R = i

print(jumlah_maks)
print(L + 1, R + 1)