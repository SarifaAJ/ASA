# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

sinyal = str(input())
N = len(sinyal)
pola = sinyal[0]
posisi = []
count = 0

for i in range(N):
    if (sinyal[i] != pola):
        posisi[count] = i + 1
        count = count + 1
    
    if (count == 0):
        print("-1\n")
    else:
        for i in range(count):
            if (i > 0):
                print(" ")

            print("%d", posisi[i])
        print("\n")