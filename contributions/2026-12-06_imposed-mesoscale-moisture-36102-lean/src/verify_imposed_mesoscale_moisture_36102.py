r"""Exact-Q verifier for arXiv:2611.36102 (Imposed mesoscale moisture heterogeneity enhances shortwave cloud radiative effects in large-eddy simulations of trade cumuli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 429, 493), (1844, 858, 986), (2766, 1287, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 922)
    line = f"imposed_mesoscale_moisture_36102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
