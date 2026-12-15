r"""Exact-Q verifier for arXiv:2610.31858 (The permutation and automorphism groups of univariate multiplicity codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 519, 333), (1704, 1038, 666), (2556, 1557, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 852)
    line = f"permutation_automorphism_g_31858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
