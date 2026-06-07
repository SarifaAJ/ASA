/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>
int main() {
    int N;
    scanf("%d", &N);
    
    int w[200];
    for (int i = 0; i < N; i++) {
        scanf("%d", &w[i]);
    }
    
    int max_total = -1;
    
    for (int i = 0; i < N; i++) {
        for (int j = i + 1; j < N; j++) {
            for (int k = j + 1; k < N; k++) {
                int WA = w[i];
                int WB = w[j];
                int WC = w[k];
                
                int S = (WA * WB) + (WB * WC) + (WC * WA);
                
                if (S % 2 == 1) { // S ganjil
                    int total = WA + WB + WC;
                    if (total > max_total) {
                        max_total = total;
                    }
                }
            }
        }
    }
    
    printf("%d\n", max_total);
    
    return 0;
}