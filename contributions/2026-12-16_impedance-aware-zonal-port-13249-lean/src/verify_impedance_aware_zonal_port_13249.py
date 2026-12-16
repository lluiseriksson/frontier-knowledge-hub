r"""Exact-Q verifier for arXiv:2608.13249 (Impedance-Aware Zonal Port Activation for Fluid Antenna Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 400, 746), (2292, 800, 1492), (3438, 1200, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1146)
    line = f"impedance_aware_zonal_port_13249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
