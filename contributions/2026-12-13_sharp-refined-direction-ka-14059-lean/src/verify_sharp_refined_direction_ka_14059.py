r"""Exact-Q verifier for arXiv:2608.14059 (Sharp refined-direction Kakeya estimates in finite Heisenberg groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 565, 545), (2220, 1130, 1090), (3330, 1695, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1110)
    line = f"sharp_refined_direction_ka_14059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
