#include <stdio.h>

int main() {
    int N, Q;
    scanf("%d", &N);
    scanf("%d", &Q);
    
    int A[N + 1]; 
    for (int i = 1; i <= N; i++) {
        scanf("%d", &A[i]);
    }
    
    for (int q = 0; q < Q; q++) {
        int L, R;
        scanf("%d %d", &L, &R);
        
        int panjang = R - L + 1;
        int threshold = panjang / 2;
        int hasil = -1;
        
        for (int i = L; i <= R; i++) {
            int nilai = A[i];
            int frekuensi = 0;
            
            for (int j = L; j <= R; j++) {
                if (A[j] == nilai) {
                    frekuensi++;
                }
            }
            
            if (frekuensi > threshold) {
                hasil = nilai;
            }
        }        
        printf("%d\n", hasil);
    }
    return 0;
}