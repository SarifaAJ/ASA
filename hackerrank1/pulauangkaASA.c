/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    //kamus lokal
    int D, M;
    int pulau[D];
    int musnah[M];
    int tercetak = 0;

    //algoritma
    scanf("%d", &D);
    scanf("%d", &M);
    
    for (int i = 0; i < D; i++) {
        scanf("%d", &pulau[i]);
    }
    
    for (int i = 0; i < M; i++) {
        scanf("%d", &musnah[i]);
    }
    
    for (int i = 0; i < D; i++) {
        int first = 1;
        int hapus = 0;
        
        for (int j = 0; j < M; j++) {
            if (pulau[i] == musnah[j]) {
                hapus = 1;
                break;
            }
        }
        
        if (!hapus) {
            if (first) {
                printf("%d", pulau[i]);
                first = 0;
            } else {
                printf(" %d", pulau[i]);
            }
            tercetak = 1;
        }
    }
    
    if (!tercetak) {
        printf("KOSONG");
    }
    printf("\n");
    
    return 0;
}