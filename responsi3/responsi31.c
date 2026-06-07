/*# Nama : Sarifa Nuha Ardanti Jusmar
# NIM  : 24060124130082
# Lab  : C2
*/

#include <stdio.h>

int main() {
    int N, X;
    scanf("%d %d", &N, &X);

    int A[N];
    for (int i = 0; i < N; i++) {
        scanf("%d", &A[i]);
    }

    if(N < 1){
            printf("%d", &X);
        } else {
            for (int i = 0; i < N; i++) {
                if (A[i] == X){
                    printf("%d", &X);
                }
            }
        }
}