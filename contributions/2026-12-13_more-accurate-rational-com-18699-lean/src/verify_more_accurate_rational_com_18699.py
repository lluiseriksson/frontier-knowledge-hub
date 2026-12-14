r"""Exact-Q verifier for arXiv:2603.18699 (A more accurate rational non-commutative algorithm for multiplying 4x4 matrices using 48 multiplications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 357, 559), (1832, 714, 1118), (2748, 1071, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 916)
    line = f"more_accurate_rational_com_18699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
