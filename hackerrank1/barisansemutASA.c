/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    int a, b, N;
    scanf("%d", &a);
    scanf("%d", &b);
    scanf("%d", &N);
    
    int hasil[N];
    int count = 0;
    int i = 1;
    
    while (count < N) {
        int candidate = i * a;
        if (candidate % b != 0) {
            hasil[count] = candidate;
            count++;
        }
        i++;
    }
    
    for (int j = 0; j < N; j++) {
        if (j > 0) {
            printf(" ");
        }
        printf("%d", hasil[j]);
    }
    printf("\n");

    return 0;
}