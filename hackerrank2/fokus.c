// Nama : Sarifa Nuha Ardanti Jusmar
// NIM  : 24060124130082
// Lab  : C2

#include <stdio.h>

int main() {
    int N, T;
    int d[55], f[55];
    int maxFokus = 0;
    
    scanf("%d %d", &N, &T);
    
    for (int i = 0; i < N; i++) {
        scanf("%d %d", &d[i], &f[i]);
    };
    
    void playlist(int durasi, int fokus, int berulang) {
        if (fokus > maxFokus)
            maxFokus = fokus;
    
        for (int i = 0; i < N; i++) {
            if (i != berulang && d[i] < 5 && durasi + d[i] <= T) {
                playlist(durasi + d[i], fokus + f[i], i);
            }
        }
    }
    
    playlist(0, 0, -1);
    
    printf("%d\n", maxFokus);
    
    return 0;
}