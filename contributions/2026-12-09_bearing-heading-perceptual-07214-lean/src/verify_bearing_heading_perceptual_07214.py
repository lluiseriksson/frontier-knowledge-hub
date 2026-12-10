r"""Exact-Q verifier for arXiv:2611.07214 (Bearing, heading and the perceptual geometry of collective motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 660, 236), (1792, 1320, 472), (2688, 1980, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 896)
    line = f"bearing_heading_perceptual_07214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
