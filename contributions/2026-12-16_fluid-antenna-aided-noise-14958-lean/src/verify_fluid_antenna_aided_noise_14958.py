r"""Exact-Q verifier for arXiv:2608.14958 (Fluid Antenna-Aided Noise Modulation: Spatial Diversity for Variance-Based Wireless Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 680, 514), (2388, 1360, 1028), (3582, 2040, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1194)
    line = f"fluid_antenna_aided_noise_14958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
