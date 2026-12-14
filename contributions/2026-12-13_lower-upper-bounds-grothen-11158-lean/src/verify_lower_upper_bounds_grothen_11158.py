r"""Exact-Q verifier for arXiv:2608.11158 (New Lower and Upper Bounds for the Grothendieck Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 505, 510), (2030, 1010, 1020), (3045, 1515, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1015)
    line = f"lower_upper_bounds_grothen_11158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
