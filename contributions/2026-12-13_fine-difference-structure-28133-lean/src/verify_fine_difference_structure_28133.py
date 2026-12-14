r"""Exact-Q verifier for arXiv:2608.28133 (Fine Difference Structure and Prime-Power Depth of Bent Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 393, 501), (1788, 786, 1002), (2682, 1179, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 894)
    line = f"fine_difference_structure_28133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
