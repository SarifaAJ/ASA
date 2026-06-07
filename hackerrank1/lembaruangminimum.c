/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    int X;
    scanf("%d", &X);
    
    int pecahan[] = {50, 25, 10, 5, 1};
    int jumlah = 0;
    int sisa = X;
    
    for (int i = 0; i < 5; i++) {
        if (sisa >= pecahan[i]) {
            jumlah += sisa / pecahan[i];
            sisa = sisa % pecahan[i];
        }
    }
    printf("%d\n", jumlah);
    
    return 0;
}