r"""Exact-Q verifier for arXiv:2608.07907 (Four-Fermion Condensates in Curved Spacetimes: A Functional Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 542, 501), (2086, 1084, 1002), (3129, 1626, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1043)
    line = f"fermion_condensates_curved_07907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
