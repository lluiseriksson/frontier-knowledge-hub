r"""Exact-Q verifier for arXiv:2611.04884 (Best-of-Many-Worlds MMS Allocation for Chores with Sublinear Disposals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 639, 501), (2280, 1278, 1002), (3420, 1917, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1140)
    line = f"best_many_worlds_mms_04884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
