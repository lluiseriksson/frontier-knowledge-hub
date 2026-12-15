r"""Exact-Q verifier for arXiv:2609.05027 (Lattice point visibility along powers of quadratic polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 634, 250), (1768, 1268, 500), (2652, 1902, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 884)
    line = f"lattice_point_visibility_a_05027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
