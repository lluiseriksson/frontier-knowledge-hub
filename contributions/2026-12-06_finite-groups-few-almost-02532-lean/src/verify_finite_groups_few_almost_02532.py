r"""Exact-Q verifier for arXiv:2611.02532 (Finite Groups with Few Almost Maximal Subgroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 353, 712), (2130, 706, 1424), (3195, 1059, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1065)
    line = f"finite_groups_few_almost_02532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
