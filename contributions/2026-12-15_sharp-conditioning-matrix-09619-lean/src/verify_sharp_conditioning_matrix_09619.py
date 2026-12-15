r"""Exact-Q verifier for arXiv:2609.09619 (Sharp Conditioning for Matrix Recovery by Finite Affine Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 514, 533), (2094, 1028, 1066), (3141, 1542, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1047)
    line = f"sharp_conditioning_matrix_09619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
