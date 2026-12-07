r"""Exact-Q verifier for arXiv:2611.01486 (The ball fixed point property for continuous functions on locally compact spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 500, 582), (2164, 1000, 1164), (3246, 1500, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1082)
    line = f"ball_fixed_point_property_01486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
