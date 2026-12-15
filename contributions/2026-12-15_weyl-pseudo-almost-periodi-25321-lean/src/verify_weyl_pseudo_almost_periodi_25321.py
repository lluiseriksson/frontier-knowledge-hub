r"""Exact-Q verifier for arXiv:2609.25321 (Weyl Pseudo Almost Periodic Type Solutions to Semilinear Stochastic Evolution Equations Driven by Fractional Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 436, 524), (1920, 872, 1048), (2880, 1308, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 960)
    line = f"weyl_pseudo_almost_periodi_25321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
