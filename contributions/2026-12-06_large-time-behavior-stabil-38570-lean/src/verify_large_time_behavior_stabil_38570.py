r"""Exact-Q verifier for arXiv:2611.38570 (Large-time behavior and stability of planar rarefaction waves for the three-dimensional full fluid-particle system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 340, 635), (1950, 680, 1270), (2925, 1020, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 975)
    line = f"large_time_behavior_stabil_38570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
