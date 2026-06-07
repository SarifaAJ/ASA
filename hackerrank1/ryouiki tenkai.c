#include <stdio.h>

int main() {
    int SA, X, Y, N;
    scanf("%d", &SA);
    scanf("%d", &X);
    scanf("%d", &Y);
    scanf("%d", &N);
    
    int HP[N];
    for (int i = 0; i < N; i++) {
        scanf("%d", &HP[i]);
    }
    
    int t;
    scanf("%d", &t);
    
    int finalSA = SA + (X * t);
    
    for (int i = 0; i < N; i++) {
        HP[i] = HP[i] - (Y * t);
        if (HP[i] < 0) {
            HP[i] = 0;
        }
    }
    
    int menang = 1;  
    for (int i = 0; i < N; i++) {
        if (HP[i] > finalSA) {
            menang = 0;
        }
    }
    
    if (menang) {
        printf("WIN\n");
    } else {
        printf("LOSE\n");
    }
    
    return 0;
}