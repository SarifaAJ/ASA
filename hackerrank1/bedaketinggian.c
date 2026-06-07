/*Nama: Sarifa Nuha A.J.
NIM: 24060124130082*/
#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);
    
    int h[100];
    for (int i = 0; i < n; i++) {
        scanf("%d", &h[i]);
    }
    
    // Cari local maxima dan minima
    int titik[100];
    int jenis[100]; // 1 = puncak, -1 = lembah
    int count = 0;
    
    // Tambahkan titik pertama sebagai kandidat
    // Tentukan apakah pertama puncak/lembah berdasarkan sebelah kanan
    if (n > 1) {
        if (h[0] < h[1]) {
            titik[count] = 0;
            jenis[count] = -1; // lembah (awalnya naik)
            count++;
        } else if (h[0] > h[1]) {
            titik[count] = 0;
            jenis[count] = 1; // puncak (awalnya turun)
            count++;
        }
        // Jika h[0] == h[1], pertama tidak bisa ditentukan dulu, kita skip
    }
    
    // Cari local maxima/minima di tengah
    for (int i = 1; i < n - 1; i++) {
        // Cari kiri lebih rendah (setelah datar)
        int kiri = i - 1;
        while (kiri >= 0 && h[kiri] == h[i]) {
            kiri--;
        }
        
        // Cari kanan lebih rendah (setelah datar)
        int kanan = i + 1;
        while (kanan < n && h[kanan] == h[i]) {
            kanan++;
        }
        
        if (kiri >= 0 && kanan < n) {
            if (h[kiri] < h[i] && h[kanan] < h[i]) {
                // Puncak
                titik[count] = i;
                jenis[count] = 1;
                count++;
            } else if (h[kiri] > h[i] && h[kanan] > h[i]) {
                // Lembah
                titik[count] = i;
                jenis[count] = -1;
                count++;
            }
        }
    }
    
    // Tambahkan titik terakhir sebagai kandidat
    if (n > 1) {
        if (h[n-1] > h[n-2]) {
            titik[count] = n-1;
            jenis[count] = 1; // puncak (sebelumnya naik)
            count++;
        } else if (h[n-1] < h[n-2]) {
            titik[count] = n-1;
            jenis[count] = -1; // lembah (sebelumnya turun)
            count++;
        }
        // Jika sama, skip
    }
    
    // Cari beda maksimum antara puncak dan lembah berurutan
    int max_diff = 0;
    for (int i = 0; i < count - 1; i++) {
        if (jenis[i] != jenis[i + 1]) {
            int diff = h[titik[i]] - h[titik[i + 1]];
            if (diff < 0) diff = -diff;
            if (diff > max_diff) {
                max_diff = diff;
            }
        }
    }
    
    printf("%d\n", max_diff);
    
    return 0;
}