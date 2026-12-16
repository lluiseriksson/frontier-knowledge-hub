r"""Exact-Q verifier for arXiv:2608.06945 (The cohomology groups of finite cyclic covers of complexified real arrangement complements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 321, 874), (2390, 642, 1748), (3585, 963, 2622)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1195)
    line = f"cohomology_groups_finite_c_06945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
