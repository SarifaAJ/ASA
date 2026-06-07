# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

N, W = map(int, input().split())

nilai_historis = []
berat_artefak = []

for _ in range(N):
    v, w = map(int, input().split())
    nilai_historis.append(v)
    berat_artefak.append(w)

max_nilai = [[0] * (W + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(W + 1):

        # tidak ambil item ke-i
        max_nilai[i][j] = max_nilai[i - 1][j]

        # ambil item ke-i
        if berat_artefak[i - 1] <= j:

            if i == 1:
                max_nilai[i][j] = max(max_nilai[i][j], nilai_historis[i - 1])

            else:
                max_nilai[i][j] = max(
                    max_nilai[i][j],
                    max_nilai[i - 2][j - berat_artefak[i - 1]] + nilai_historis[i - 1]
                )

print(max_nilai[N][W])