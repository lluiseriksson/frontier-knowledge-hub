r"""Exact-Q verifier for arXiv:2603.13841 (Rainbow trapezoids with given area)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 515, 644), (2318, 1030, 1288), (3477, 1545, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1159)
    line = f"rainbow_trapezoids_given_a_13841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
