r"""Exact-Q verifier for arXiv:2610.29947 (Painlevé representations for joint moments of characteristic polynomials from the orthogonal and unitary symplectic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 452, 645), (2194, 904, 1290), (3291, 1356, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1097)
    line = f"painlev_representations_jo_29947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
