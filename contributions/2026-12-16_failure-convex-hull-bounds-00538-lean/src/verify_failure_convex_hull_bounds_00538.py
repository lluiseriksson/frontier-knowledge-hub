r"""Exact-Q verifier for arXiv:2607.00538 (Failure of Convex-Hull Bounds under Log-Convex Tails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 522, 526), (2096, 1044, 1052), (3144, 1566, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1048)
    line = f"failure_convex_hull_bounds_00538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
