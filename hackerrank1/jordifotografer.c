/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    int N, M;
    scanf("%d", &N);
    scanf("%d", &M);
    
    int A[51][51]; 
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= M; j++) {
            scanf("%d", &A[i][j]);
        }
    }
    
    long long sum[51][51] = {0};
    for (int i = 1; i <= N; i++) {
        for (int j = 1; j <= M; j++) {
            sum[i][j] = A[i][j] + sum[i-1][j] + sum[i][j-1] - sum[i-1][j-1];
        }
    }
    
    long long best_p = 0;
    int best_n = 0;
    int best_x = 0;
    int best_y = 0;
    
    int max_n;
    if (N < M) {
        max_n = N;
    } else {
        max_n = M;
    }
    
    for (int n = 1; n <= max_n; n++) {
        for (int x = 1; x <= N - n + 1; x++) {
            for (int y = 1; y <= M - n + 1; y++) {
                int x2 = x + n - 1;
                int y2 = y + n - 1;
                
                long long total = sum[x2][y2] - sum[x-1][y2] - sum[x2][y-1] + sum[x-1][y-1];
                
                if (total > best_p) {
                    best_p = total;
                    best_n = n;
                    best_x = x;
                    best_y = y;
                } else if (total == best_p) {
                    if (n > best_n) {
                        best_n = n;
                        best_x = x;
                        best_y = y;
                    } else if (n == best_n) {
                        if (x < best_x) {
                            best_x = x;
                            best_y = y;
                        } else if (x == best_x && y < best_y) {
                            best_y = y;
                        }
                    }
                }
            }
        }
    }
    
    printf("%lld %d %d %d\n", best_p, best_n, best_x, best_y);
    
    return 0;
}