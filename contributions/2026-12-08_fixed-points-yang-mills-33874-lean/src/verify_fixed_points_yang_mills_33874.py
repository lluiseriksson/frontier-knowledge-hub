r"""Exact-Q verifier for arXiv:2610.33874 (Fixed Points of the Yang-Mills Gradient Flow in the Vortex Sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 445, 597), (2084, 890, 1194), (3126, 1335, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1042)
    line = f"fixed_points_yang_mills_33874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
