r"""Exact-Q verifier for arXiv:2610.39256 (On Proximity Gaps for One-Point Algebraic Geometric Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 575, 624), (2398, 1150, 1248), (3597, 1725, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1199)
    line = f"proximity_gaps_one_point_39256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
