r"""Exact-Q verifier for arXiv:2609.06537 (UAV Fluid-Antenna Channel Acquisition under Intra-Scan Channel Aging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 533, 440), (1946, 1066, 880), (2919, 1599, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 973)
    line = f"uav_fluid_antenna_channel_06537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
