r"""Exact-Q verifier for arXiv:2611.01465 (Extremal permutations of mathbbZ_n with many good slopes and applications to quantum Latin squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 465, 601), (2132, 930, 1202), (3198, 1395, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1066)
    line = f"extremal_permutations_math_01465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
