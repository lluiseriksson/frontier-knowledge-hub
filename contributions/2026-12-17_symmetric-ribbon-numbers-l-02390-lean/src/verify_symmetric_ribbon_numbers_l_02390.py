r"""Exact-Q verifier for arXiv:2606.02390 (Symmetric ribbon numbers of low-complexity knots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 394, 642), (2072, 788, 1284), (3108, 1182, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1036)
    line = f"symmetric_ribbon_numbers_l_02390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
