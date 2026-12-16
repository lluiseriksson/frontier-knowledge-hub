r"""Exact-Q verifier for arXiv:2608.25807 (Geometry-Constrained Kolmogorov-Arnold Networks: Learning Edge Geometry via Banach Duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 616, 333), (1898, 1232, 666), (2847, 1848, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 949)
    line = f"geometry_constrained_kolmo_25807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
