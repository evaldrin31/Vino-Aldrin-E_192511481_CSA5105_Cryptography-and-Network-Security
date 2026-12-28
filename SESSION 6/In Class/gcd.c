/* Vino Aldrin E, 192511481 */
#include <stdio.h>
int main() {
    int a, b, r;
    printf("Enter two numbers: ");
    if (scanf("%d %d", &a, &b) != 2 || a <= 0 || b <= 0) return 1;
    while (b != 0) {
        r = a % b;
        printf("%d = %d x %d + %d\n", a, a / b, b, r);
        a = b;
        b = r;
    }
    printf("GCD = %d%s\n", a, a == 1 ? ", relatively prime" : "");
    return 0;
}
