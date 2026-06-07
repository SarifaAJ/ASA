/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082
Lab: C2*/
#include <stdio.h>
#include <string.h>

int main() {
    int k;
    scanf("%d", &k);
    char n[k];
    scanf("%s", n);
    
    int p = strlen(p);
    
    

    for (int i = 0; i < k; i++) {
        ++; 
    }

    for (int i = 0; i < k; i++) {
        printf(n) ;
    }
    
    int hasil = 1;
    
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