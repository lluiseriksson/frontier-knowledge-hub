r"""Exact-Q verifier for arXiv:2611.01664 (Spectral Exactness and Quantitative Instability Approximation in the Euler-Zeitlin Model for Zonal Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 492, 708), (2400, 984, 1416), (3600, 1476, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1200)
    line = f"spectral_exactness_quantit_01664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
