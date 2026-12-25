// Toy for Orders of Magnitude: is "fight at home with fortifications" vs "intercept in transit"
// a real dilemma under Lanchester's square law? Lantern, 2026-12-24. Not game code; a sketch.
// Defender D ships, attacker A ships (equal per-ship firepower). At home the defender adds a
// fortification with firepower F (in ship-equivalents) and hit points F (it soaks attacker fire
// first). Some of the attacker's fire at home spills onto the system itself: collateral damage
// = spill * (attacker fire spent), capped at the system's value V. If the defender loses at home,
// the whole system (V) is lost. Intercepting means fighting in the open, no fort, no collateral,
// but it only works with detection probability p; on failure the battle happens at home anyway.
#include <cstdio>
#include <algorithm>
#include <cstdlib>
#include <cmath>
struct Out { double defLost, collateral, systemLost, attackerLeft, defenderLeft; };
Out battle(double A, double D, double F, bool home, double spill, double V) {
    double fortHP = home ? F : 0, fortFP = home ? F : 0, fired = 0, D0 = D;
    const double dt = 1e-3;
    while (A > 1e-6 && (D > 1e-6 || fortHP > 1e-6)) {
        double atk = A * dt, def = (D + (fortHP > 0 ? fortFP : 0)) * dt;
        fired += atk;
        if (fortHP > 0) fortHP = std::max(0.0, fortHP - atk); else D = std::max(0.0, D - atk);
        A = std::max(0.0, A - def);
    }
    double coll = home ? std::min(V, spill * fired) : 0;
    bool lost = (A > 1e-6);
    return { D0 - D, coll, (home && lost) ? V : 0, A, D };
}
double cost(const Out& o) { return o.defLost + o.collateral + o.systemLost; }
double interceptCost(double A, double D, double F, double spill, double V) {
    Out o = battle(A, D, F, false, spill, V);
    double c = o.defLost;
    if (o.attackerLeft > 1e-6) c += cost(battle(o.attackerLeft, 0.0, F, true, spill, V)); // they reach the system; only the fort is left
    return c;
}
void grid(double p, double spill, double V);
int main(int argc, char** argv) {
    if (argc > 1) { grid(atof(argv[1]), atof(argv[2]), atof(argv[3])); return 0; }
    for (double spill : {0.3, 1.0, 2.0}) for (double V : {1.5, 5.0}) grid(0.7, spill, V);
}
void grid(double p, double spill, double V) {
    const double D = 1.0;
    std::printf("Defender cost, home vs intercept (D=1, p=%.2f, spill=%.1f, system value V=%.1f)\n", p, spill, V);
    std::printf("rows: attacker A/D; cols: fort strength F/D. H = fight at home is cheaper, I = intercept is cheaper, = within 5%%\n\n      ");
    for (double F = 0; F <= 1.51; F += 0.25) std::printf("%5.2f", F);
    std::printf("\n");
    for (double A = 0.5; A <= 2.01; A += 0.25) {
        std::printf("%5.2f ", A);
        for (double F = 0; F <= 1.51; F += 0.25) {
            double home = cost(battle(A, D, F, true, spill, V));
            double inter = p * interceptCost(A, D, F, spill, V) + (1 - p) * home;
            char c = std::abs(home - inter) < 0.05 * std::max(home, inter) ? '=' : (home < inter ? 'H' : 'I');
            std::printf("    %c", c);
        }
        std::printf("\n");
    }
    std::printf("\n");
}
