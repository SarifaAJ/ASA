# Nama: Sarifa Nuha Ardanti J
# NIM: 24060124130082
# Lab: C2

N, K = map(int, input().split())
S = input().strip()

panjang_kode = [0] * (N + 1)
panjang_kode[1] = 1

for i in range(2, N + 1):
    panjang_kode[i] = 2 * panjang_kode[i - 1] + 1

def solve(n, k):
    if n == 1:
        return S

    mid = panjang_kode[n - 1] + 1

    mid_char = chr((ord(S) - ord('A') + (n - 1)) % 26 + ord('A'))

    if k == mid:
        return mid_char
    elif k < mid:
        return solve(n - 1, k)
    else:
        return solve(n - 1, panjang_kode[n] - k + 1)

print(solve(N, K))