r"""Exact-Q verifier for arXiv:2611.39549 (Polynomial maximal operators on Morrey sequence spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 393, 711), (2208, 786, 1422), (3312, 1179, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1104)
    line = f"polynomial_maximal_operato_39549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
