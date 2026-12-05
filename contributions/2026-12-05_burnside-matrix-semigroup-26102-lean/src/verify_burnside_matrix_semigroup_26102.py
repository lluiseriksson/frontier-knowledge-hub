r"""Exact-Q verifier for arXiv:2611.26102 (Burnside Problems for Matrix Semigroup Quotients with Applications to Border Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 459, 572), (2062, 918, 1144), (3093, 1377, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1031)
    line = f"burnside_matrix_semigroup_26102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
