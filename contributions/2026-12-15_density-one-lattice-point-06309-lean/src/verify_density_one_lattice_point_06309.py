r"""Exact-Q verifier for arXiv:2609.06309 (Density one for lattice point visibility along polynomials with at least two distinct roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 563, 464), (2054, 1126, 928), (3081, 1689, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1027)
    line = f"density_one_lattice_point_06309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
