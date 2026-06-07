/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>
#include <string.h>

int main() {
    char sinyal[100001];
    scanf("%s", sinyal);
    
    int N = strlen(sinyal);
    char pola = sinyal[0];
    
    int posisi[100000];
    int count = 0;
    
    for (int i = 0; i < N; i++) {
        if (sinyal[i] != pola) {
            posisi[count] = i + 1; 
            count++;
        }
    }
    
    if (count == 0) {
        printf("-1\n");
    } else {
        for (int i = 0; i < count; i++) {
            if (i > 0) {
                printf(" ");
            }
            printf("%d", posisi[i]);
        }
        printf("\n");
    }
    
    return 0;
}