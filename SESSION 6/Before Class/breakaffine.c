/* Breaking an affine cipher with letter frequencies
   Vino Aldrin E, 192511481 */
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int main() {
    char text[600];
    int count[26] = {0}, first = 0, second = -1, a, b, inv = 1;
    printf("Enter the ciphertext: ");
    if (!fgets(text, sizeof text, stdin)) return 1;
    text[strcspn(text, "\n")] = 0;
    for (int i = 0; text[i]; i++)
        if (isalpha((unsigned char)text[i])) count[toupper((unsigned char)text[i]) - 'A']++;
    for (int i = 1; i < 26; i++) if (count[i] > count[first]) first = i;
    for (int i = 0; i < 26; i++)
        if (i != first && (second < 0 || count[i] > count[second])) second = i;
    printf("\nMost frequent letter:  %c (%d times), so E -> %c\n", first + 'A', count[first], first + 'A');
    printf("Second most frequent:  %c (%d times), so T -> %c\n", second + 'A', count[second], second + 'A');
    /* 4a + b = first and 19a + b = second, so 15a = second - first, inverse of 15 is 7 */
    a = 7 * (second - first + 26) % 26;
    b = ((first - 4 * a) % 26 + 26) % 26;
    printf("a = %d, b = %d\n", a, b);
    if (a % 2 == 0 || a == 13) {
        printf("This a is not allowed, so the guess E and T is wrong for this text\n");
        return 1;
    }
    while (a * inv % 26 != 1) inv++;
    printf("Inverse of a = %d, so p = %d(C - %d) mod 26\n\nPlaintext: ", inv, inv, b);
    for (int i = 0; text[i]; i++) {
        char base = isupper((unsigned char)text[i]) ? 'A' : 'a';
        if (isalpha((unsigned char)text[i])) putchar(inv * (text[i] - base + 26 - b) % 26 + base);
        else putchar(text[i]);
    }
    printf("\n");
    return 0;
}
