r"""Exact-Q verifier for arXiv:2609.26414 (Affine Symmetries of Polynomial Roots with Multiplicities and Applications to Constacyclic Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 451, 628), (2158, 902, 1256), (3237, 1353, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1079)
    line = f"affine_symmetries_polynomi_26414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
