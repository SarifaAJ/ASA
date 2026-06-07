/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    //kamus lokal
    int N;

    //algoritma
    scanf("%d", &N);
    
    int A[N];
    for (int i = 0; i < N; i++) {
        scanf("%d", &A[i]);
    }
    
    int maks = 0;
    
    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            int jumlah = A[i] + A[j];
            if (jumlah > maks) {
                maks = jumlah;
            }
        }
    }
    
    printf("%d\n", maks);
    
    return 0;
}