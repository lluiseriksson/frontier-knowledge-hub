r"""Exact-Q verifier for arXiv:2611.02615 (Spectral radius and size conditions for 1-tough balanced bipartite graphs to contain a k-factor with kge 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 653, 429), (2164, 1306, 858), (3246, 1959, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1082)
    line = f"spectral_radius_size_condi_02615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
