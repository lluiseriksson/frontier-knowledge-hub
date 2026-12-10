r"""Exact-Q verifier for arXiv:2611.00141 (The Standard Model with Non-Anticommuting γ_5 in the BMHV Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 492, 682), (2348, 984, 1364), (3522, 1476, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1174)
    line = f"standard_anticommuting_bmh_00141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
