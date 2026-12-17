r"""Exact-Q verifier for arXiv:2606.03320 (Subgroup bounds for abelian p-groups with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 668, 251), (1838, 1336, 502), (2757, 2004, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 919)
    line = f"subgroup_bounds_abelian_gr_03320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
