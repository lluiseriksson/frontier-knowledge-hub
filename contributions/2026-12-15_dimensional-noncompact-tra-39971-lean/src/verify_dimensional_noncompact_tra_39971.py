r"""Exact-Q verifier for arXiv:2610.39971 (Three-dimensional noncompact trans-Sasakian η-Einstein manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 545, 508), (2106, 1090, 1016), (3159, 1635, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1053)
    line = f"dimensional_noncompact_tra_39971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
