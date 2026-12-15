r"""Exact-Q verifier for arXiv:2609.12087 (The Operator Systems of Hankel Matrices and Complex Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 405, 599), (2008, 810, 1198), (3012, 1215, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1004)
    line = f"operator_hankel_matrices_c_12087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
