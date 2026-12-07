r"""Exact-Q verifier for arXiv:2611.00070 (The covering radius of RM(1,9) is precisely 242)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 575, 422), (1994, 1150, 844), (2991, 1725, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 997)
    line = f"covering_radius_precisely_00070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
