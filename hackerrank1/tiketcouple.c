/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    int N, T;
    scanf("%d", &N);
    scanf("%d", &T);
    
    int tiket[N];
    for (int i = 0; i < N; i++) {
        scanf("%d", &tiket[i]);
    }
    
    int maks_produk = -1;
    
    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            if (tiket[i] + tiket[j] == T) {
                int produk = tiket[i] * tiket[j];
                if (produk > maks_produk) {
                    maks_produk = produk;
                }
            }
        }
    }   
    printf("%d\n", maks_produk);
    
    return 0;
}