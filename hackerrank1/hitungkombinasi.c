/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>
#include <string.h>

int main() {
    char kata[100];
    scanf("%s", kata);
    
    int N = strlen(kata);
    
    int frek[26] = {0};
    for (int i = 0; i < N; i++) {
        frek[kata[i] - 'A']++; 
    }
    
    int hasil = 1;

    int pembagi[100]; 
    int idx_pembagi = 0;
    
    for (int i = 0; i < 26; i++) {
        for (int j = 2; j <= frek[i]; j++) {
            pembagi[idx_pembagi++] = j;
        }
    }
    
    for (int i = 2; i <= N; i++) {
        hasil = hasil * i;
        
        for (int j = 0; j < idx_pembagi; j++) {
            if ((pembagi[j] > 1) && (hasil % pembagi[j] == 0)) {
                hasil /= pembagi[j];
                pembagi[j] = 1;
            }
        }
    }
    
    printf("%d\n", hasil);
    
    return 0;
}