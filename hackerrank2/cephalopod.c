// Nama : Sarifa Nuha Ardanti Jusmar
// NIM  : 24060124130082
// Lab  : C2

#include <stdio.h>
#include <string.h>
#include <stdbool.h>

int main() {
    char N[1001];
    scanf("%s", N);
    
    int cariXY(char *N, int i) {
        if (i >= strlen(N) - 1) {
            return 0;
        }
        if (N[i] == 'X' && N[i + 1] == 'Y') {
            return 1 + cariXY(N, i + 2);
        } else {
            return cariXY(N, i + 1);
        }
    }
    
    int jumlah = cariXY(N, 0);
    
    if (jumlah % 2 == 0) {
        printf("True\n");
    } else {
        printf("False\n");
    }
    
    return 0;
}