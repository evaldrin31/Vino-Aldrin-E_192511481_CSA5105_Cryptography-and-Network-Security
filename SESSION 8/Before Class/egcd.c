/* Extended Euclidean Algorithm and Fermat's Little Theorem
   Vino Aldrin E, 192511481 */
#include <stdio.h>
int main() {
    long a, n, p, x;
    printf("Enter a and n: ");
    if (scanf("%ld %ld", &a, &n) != 2 || a < 1 || n < 2) return 1;
    long r1 = n, r2 = a % n, t1 = 0, t2 = 1;
    printf("%5s %6s %6s %5s %6s %6s %6s\n", "q", "r1", "r2", "r", "t1", "t2", "t");
    while (r2 > 0) {
        long q = r1 / r2, r = r1 - q * r2, t = t1 - q * t2;
        printf("%5ld %6ld %6ld %5ld %6ld %6ld %6ld\n", q, r1, r2, r, t1, t2, t);
        r1 = r2; r2 = r;
        t1 = t2; t2 = t;
    }
    if (r1 == 1) printf("GCD = 1, inverse of %ld mod %ld = %ld\n", a, n, (t1 + n) % n);
    else printf("GCD = %ld, no inverse\n", r1);
    printf("Enter x and a prime p: ");
    if (scanf("%ld %ld", &x, &p) != 2 || p < 2) return 1;
    long y = 1;
    for (int i = 1; i <= p - 2; i++) y = y * (x % p) % p;
    printf("x^(p-1) mod p = %ld\n", y * x % p);
    printf("x^(p-2) mod p = %ld, the inverse of x\n", y);
    return 0;
}
