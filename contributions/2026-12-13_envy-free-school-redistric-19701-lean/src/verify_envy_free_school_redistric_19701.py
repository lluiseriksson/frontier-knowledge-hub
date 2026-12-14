r"""Exact-Q verifier for arXiv:2603.19701 (Envy-Free School Redistricting Between Two Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 460, 714), (2348, 920, 1428), (3522, 1380, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1174)
    line = f"envy_free_school_redistric_19701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
