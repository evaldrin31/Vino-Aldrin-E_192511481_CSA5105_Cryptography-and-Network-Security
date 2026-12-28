/* hides a message in the last bit of the blue values of a 24-bit BMP image
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
unsigned char *load(const char *name, long *size) {
    FILE *f = fopen(name, "rb");
    unsigned char *b;
    if (!f) { printf("%s not found\n", name); exit(1); }
    fseek(f, 0, SEEK_END);
    *size = ftell(f);
    rewind(f);
    b = malloc(*size + 1);
    if (!b || fread(b, 1, *size, f) != (size_t)*size || *size < 54 || b[0] != 'B' || b[1] != 'M' || b[28] != 24) {
        printf("%s is not a 24-bit BMP\n", name);
        exit(1);
    }
    fclose(f);
    return b;
}
/* place of the blue value of pixel i, rows are filled up to a multiple of 4 bytes */
long blue(unsigned char *b, long i) {
    long start = b[10] | b[11] << 8 | b[12] << 16, w = b[18] | b[19] << 8 | b[20] << 16;
    return start + i / w * ((w * 3 + 3) / 4 * 4) + i % w * 3;
}
int main() {
    char msg[200], out[201];
    long size, i = 0, changed = 0;
    int n, k;
    unsigned char *b = load("original.bmp", &size);
    printf("Enter the message: ");
    if (!fgets(msg, sizeof msg, stdin)) return 1;
    msg[strcspn(msg, "\r\n")] = 0;
    n = strlen(msg) + 1;   /* the 0 at the end marks where the message stops */
    if (blue(b, n * 8L) >= size) { printf("The image is too small\n"); return 1; }
    for (k = 0; k < n; k++)
        for (int bit = 7; bit >= 0; bit--, i++) {
            unsigned char *p = &b[blue(b, i)], old = *p;
            *p = (*p & 254) | ((msg[k] >> bit) & 1);
            if (*p != old) changed++;
        }
    FILE *f = fopen("hidden.bmp", "wb");
    if (!f || fwrite(b, 1, size, f) != (size_t)size) return 1;
    fclose(f);
    free(b);
    printf("Message hidden in hidden.bmp, %ld pixels changed by 1\n", changed);
    b = load("hidden.bmp", &size);   /* read it back from the new file */
    i = 0;
    for (k = 0; k < 200; k++) {
        int v = 0;
        for (int bit = 0; bit < 8; bit++) v = v * 2 + (b[blue(b, i++)] & 1);
        out[k] = v;
        if (!v) break;
    }
    out[200] = 0;
    printf("Message read back: %s\n", out);
    free(b);
    return 0;
}
