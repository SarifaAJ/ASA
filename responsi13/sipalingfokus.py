# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

N, T = map(int, input().split())

for _ in range(N):
    d, f = map(int, input().split())

maxFokus = 0

def playlist(durasi, fokus, berulang):
    if (fokus > maxFokus):
        maxFokus = fokus

    for i in range(N):
        if (i != berulang and d[i] < 5 and durasi + d[i] <= T):
            playlist(durasi + d[i], fokus + f[i], i)
    
print(maxFokus)