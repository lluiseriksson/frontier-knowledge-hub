"""Exact-Q audit for arXiv:2612.03553 (M. C. Cassidy, Clare C. Yu, S. N. Coppersmith):
Anomalous time-dependence of large-scale quasiparticle creation events in superconductors (TLS avalanches):
exact rational verification of subcritical branching avalanche suppression: for branching ratio
0 <= rho < 1, total expected cascade sum_{k=0}^n rho^k = (1 - rho^{n+1})/(1 - rho) < 1/(1 - rho)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact geometric avalanche cascade sum at subcritical branching ratios rho in {1/4, 1/2, 3/4}:
    for rho in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        ceiling = Fraction(1) / (1 - rho)
        s = Fraction(0)
        for n in range(10):
            s += rho**n
            assert s == (1 - rho**(n + 1)) / (1 - rho)
            assert s < ceiling
    # Strain-suppressed rho2 = 1/4 vs unstrained rho1 = 3/4: ceiling drops 4 -> 4/3 (3x reduction!):
    assert (Fraction(1) / (1 - Fraction(3, 4))) / (Fraction(1) / (1 - Fraction(1, 4))) == 3
    checks.append("tls_avalanche_subcrit:geom_sum_3x10=30/30,strain_drop=3x")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TLS_AVALANCHE_SUBCRIT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
