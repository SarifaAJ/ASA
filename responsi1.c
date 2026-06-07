//Nama  : Sarifa Nuha Ardanti Jusmar
//NIM   : 24060124130082

#include <stdio.h>
#include <stdlib.h>

int main() {
    //kamus lokal
    int N;
    scanf("%d", &N);
    int T;
    scanf("%d", &T);
    
    int virus[51][51];
    int p = -1;
    int x = 1;
    int y = 1;
    
    //algoritma
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= N; j++) {
            scanf("%d", &virus[i][j]);
        }
    }
    
    for (int a = 1; a <= N; a++) {
        for (int b = 1; b <= N; b++) {
            int total = 0;
            
            for (int i = 1; i <= N; i++) {
                for (int j = 1; j <= N; j++) {
                    int jarak = abs(i - a) + abs(j - b);
                    if (jarak <= T) {
                        total += virus[i][j];
                    }
                }
            }
            
            if (total > p) {
                p = total;
                x = a;
                y = b;
            } else if (total == p) {
                if (a < x) {
                    x = a;
                    y = b;
                } else if (a == x && b < y) {
                    y = b;
                }
            }
        }
    }
    
    printf("%d %d %d\n", p, x, y);
    
    return 0;
}