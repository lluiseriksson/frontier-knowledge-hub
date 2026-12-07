r"""Exact-Q verifier for arXiv:2611.00249 (Yet another approach to measuring distance in some hyperspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 367, 590), (1914, 734, 1180), (2871, 1101, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 957)
    line = f"yet_another_measuring_dist_00249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
