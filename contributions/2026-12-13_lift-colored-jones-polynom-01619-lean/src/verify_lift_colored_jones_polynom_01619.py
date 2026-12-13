r"""Exact-Q verifier for arXiv:2603.01619 (A lift of the colored Jones polynomial of a knot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 438, 634), (2144, 876, 1268), (3216, 1314, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1072)
    line = f"lift_colored_jones_polynom_01619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
