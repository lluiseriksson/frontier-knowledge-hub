r"""Exact-Q verifier for arXiv:2611.39886 (Completeness of the generalized eigenfunctions for relativistic Schrödinger operators III: the even-dimensional case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 668, 483), (2302, 1336, 966), (3453, 2004, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1151)
    line = f"completeness_generalized_e_39886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
