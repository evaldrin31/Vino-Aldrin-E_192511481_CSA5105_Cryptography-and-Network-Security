/* Modular arithmetic and modular inverse
   Vino Aldrin E, 192511481 */
#include <stdio.h>
int mod(int x, int n) { return (x % n + n) % n; }
int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
int main() {
    int a, b, n;
    printf("Enter a, b and n: ");
    if (scanf("%d %d %d", &a, &b, &n) != 3 || n < 2) return 1;
    a = mod(a, n);
    b = mod(b, n);
    printf("a mod n = %d, b mod n = %d\n", a, b);
    printf("(a + b) mod n = %d\n", (a + b) % n);
    printf("(a - b) mod n = %d\n", mod(a - b, n));
    printf("(a x b) mod n = %d\n", a * b % n);
    if (gcd(a, n) != 1) {
        printf("gcd(%d, %d) = %d, so a has no inverse\n", a, n, gcd(a, n));
        return 0;
    }
    for (int i = 1; i < n; i++)
        if (a * i % n == 1) printf("Inverse of %d = %d, because %d x %d = %d\n", a, i, a, i, a * i);
    return 0;
}
