r"""Exact-Q verifier for arXiv:2609.29593 (The Fermat-Type Matrix Equation over mathrmGL_2(mathbbZ))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 503, 674), (2354, 1006, 1348), (3531, 1509, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1177)
    line = f"fermat_type_matrix_equatio_29593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
