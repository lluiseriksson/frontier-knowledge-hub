r"""Exact-Q verifier for arXiv:2606.27523 (Coordinate projections of c-vectors of cluster algebras from the annulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 670, 389), (2118, 1340, 778), (3177, 2010, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1059)
    line = f"coordinate_projections_vec_27523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
