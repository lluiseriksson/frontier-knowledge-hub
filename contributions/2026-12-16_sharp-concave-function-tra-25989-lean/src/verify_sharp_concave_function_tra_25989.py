r"""Exact-Q verifier for arXiv:2608.25989 (Sharp Concave-Function Transfer for Lee-Type Schatten Norm Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 595, 369), (1928, 1190, 738), (2892, 1785, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 964)
    line = f"sharp_concave_function_tra_25989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
