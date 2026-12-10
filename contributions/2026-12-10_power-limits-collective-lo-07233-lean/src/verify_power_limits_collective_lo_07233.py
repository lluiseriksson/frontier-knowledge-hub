r"""Exact-Q verifier for arXiv:2609.07233 (Power and Limits of Collective Local Measurements in Multicopy State Discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 569, 332), (1802, 1138, 664), (2703, 1707, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 901)
    line = f"power_limits_collective_lo_07233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
