/* Euler's phi function and Euler's theorem
   Vino Aldrin E, 192511481 */
#include <stdio.h>
long gcd(long a, long b) { return b ? gcd(b, a % b) : a; }
long power(long a, long e, long n) {    /* square and multiply */
    long r = 1 % n;
    for (a %= n; e; e /= 2) { if (e % 2) r = r * a % n; a = a * a % n; }
    return r;
}
int main() {
    long a, n, p, x, phi, count = 0, i;
    printf("Enter a and n: ");
    if (scanf("%ld %ld", &a, &n) != 2 || a < 1 || n < 2 || n > 1000000) { printf("Invalid input\n"); return 1; }
    phi = n; x = n;
    printf("Prime factors of %ld:", n);
    for (p = 2; p * p <= x; p++)
        if (x % p == 0) {
            printf(" %ld", p);
            while (x % p == 0) x /= p;
            phi = phi / p * (p - 1);
        }
    if (x > 1) { printf(" %ld", x); phi = phi / x * (x - 1); }
    for (i = 1; i <= n; i++) if (gcd(i, n) == 1) count++;
    printf("\nphi(%ld) by formula  = %ld\nphi(%ld) by counting = %ld\n", n, phi, n, count);
    printf("gcd(%ld, %ld) = %ld\n", a, n, gcd(a, n));
    printf("%ld^%ld mod %ld = %ld\n", a, phi, n, power(a, phi, n));
    if (gcd(a, n) == 1) printf("Euler's theorem holds. Inverse of %ld mod %ld = %ld\n", a, n, power(a, phi - 1, n));
    else printf("a and n are not relatively prime: the theorem does not apply\n");
    return 0;
}
