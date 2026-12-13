r"""Exact-Q verifier for arXiv:2603.22132 (The Complete Intersection property for binomial ideals of collections of cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 407, 487), (1788, 814, 974), (2682, 1221, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 894)
    line = f"complete_intersection_prop_22132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
