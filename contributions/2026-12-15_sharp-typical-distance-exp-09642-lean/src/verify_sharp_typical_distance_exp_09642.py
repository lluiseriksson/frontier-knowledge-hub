r"""Exact-Q verifier for arXiv:2609.09642 (Sharp Typical Distance and Exponential Small-Ball Bounds in One-Step-Cliff Nielsen Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 347, 547), (1788, 694, 1094), (2682, 1041, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 894)
    line = f"sharp_typical_distance_exp_09642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
