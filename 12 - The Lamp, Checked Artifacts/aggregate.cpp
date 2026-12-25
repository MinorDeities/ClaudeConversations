// Toy 2 for Orders of Magnitude: C.S. wants lower levels summarised as aggregate scores for speed.
// Under Lanchester's square law, is "sum of many separate battles" the same as "one battle with the
// summed forces"? (It shouldn't be: the square law rewards concentration.) Lantern, 2026-12-24.
#include <cstdio>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
// returns survivors {A, B}; equal per-unit effectiveness
std::pair<double,double> fight(double A, double B) {
    const double dt = 1e-3;
    while (A > 1e-9 && B > 1e-9) { double a = A, b = B; A = std::max(0.0, A - b*dt); B = std::max(0.0, B - a*dt); }
    return {A, B};
}
int main() {
    std::mt19937 rng(42);
    std::printf("sectors  A_total  B_total | separate: A_left  B_left | aggregate: A_left  B_left\n");
    for (int trial = 0; trial < 6; ++trial) {
        int n = 10;
        std::uniform_real_distribution<double> u(0.5, 1.5);
        std::vector<double> a(n), b(n);
        double sa = 0, sb = 0;
        for (int i = 0; i < n; ++i) { a[i] = u(rng); b[i] = u(rng) * (0.9 + 0.05*trial); sa += a[i]; sb += b[i]; }
        double la = 0, lb = 0;
        for (int i = 0; i < n; ++i) { auto r = fight(a[i], b[i]); la += r.first; lb += r.second; }
        auto g = fight(sa, sb);
        std::printf("%7d  %7.2f  %7.2f | %15.2f %7.2f | %16.2f %7.2f\n", n, sa, sb, la, lb, g.first, g.second);
    }
}
