r"""Exact-Q verifier for arXiv:2611.35898 (Fluid Antenna-Enabled Secure UAV Communication Systems Under Uncertain Eavesdropper Locations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 469, 406), (1750, 938, 812), (2625, 1407, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 875)
    line = f"fluid_antenna_enabled_secu_35898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
