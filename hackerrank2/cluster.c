#include <stdio.h>

int main() {
    int R, C, D;
    scanf("%d %d %d", &R, &C, &D);

    int T[55][55];

    for (int i = 0; i < R; i++) {
        for (int j = 0; j < C; j++) {
            scanf("%d", &T[i][j]);
        }
    }

    int suhu = -1;

    for (int i = 0; i <= R - 3; i++) {
        for (int j = 0; j <= C - 3; j++) {

            int jumlah = 0;
            int max = T[i][j];
            int min = T[i][j];

            for (int x = i; x < i + 3; x++) {
                for (int y = j; y < j + 3; y++) {
                    jumlah += T[x][y];

                    if (T[x][y] > max)
                        max = T[x][y];

                    if (T[x][y] < min)
                        min = T[x][y];
                }
            }

            if (max - min >= D) {
                if (jumlah > suhu)
                    suhu = jumlah;
            }
        }
    }

    printf("%d\n", suhu);

    return 0;
}