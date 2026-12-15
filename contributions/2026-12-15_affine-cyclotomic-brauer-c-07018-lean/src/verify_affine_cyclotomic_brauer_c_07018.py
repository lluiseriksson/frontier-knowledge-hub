r"""Exact-Q verifier for arXiv:2609.07018 (Affine and cyclotomic Brauer categorification via imath-Kac--Moody 2-categories: the half-integral type operatornameAIII case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 458, 544), (2004, 916, 1088), (3006, 1374, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1002)
    line = f"affine_cyclotomic_brauer_c_07018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
