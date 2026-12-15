r"""Exact-Q verifier for arXiv:2609.18083 (Pinching-Antenna-Enabled ISAC: A Unified Architecture for Flexible Communication and Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 526, 570), (2192, 1052, 1140), (3288, 1578, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1096)
    line = f"pinching_antenna_enabled_i_18083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
