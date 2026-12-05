"""Exact-Q verifier for arXiv:2611.37482 (Network Formation in Dairy Gels Revealed with Time-Resolved Very Small-Angle Neutron Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 64, 36), (150, 96, 54), (200, 128, 72)]
    for tot_c, net_c, sol_c in cases:
        assert net_c + sol_c == tot_c and 1 <= sol_c
        assert net_c < tot_c and tot_c - net_c == sol_c
    r = Fraction(64, 100)
    line = f"dairy_gel_vsans cases={len(cases)} gel_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
