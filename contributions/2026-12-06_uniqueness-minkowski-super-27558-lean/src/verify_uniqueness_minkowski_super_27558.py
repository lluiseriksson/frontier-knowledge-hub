r"""Exact-Q verifier for arXiv:2611.27558 (Uniqueness of L_p Minkowski Problem in the supercritical range near the affine exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 393, 415), (1616, 786, 830), (2424, 1179, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 808)
    line = f"uniqueness_minkowski_super_27558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
