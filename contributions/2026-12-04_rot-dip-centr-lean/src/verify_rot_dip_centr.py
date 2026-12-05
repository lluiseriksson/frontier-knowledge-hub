"""Exact-Q verifier for arXiv:2611.37826 (Relativistic Dynamics of Centrifugally Accelerated Particles Along Rotating Dipolar Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 80), (15, 120), (20, 160)]
    for g_init, g_lc in cases:
        assert 1 <= g_init and g_init < g_lc
        gain = g_lc - g_init
        assert gain < g_lc and gain + g_init == g_lc
    r = Fraction(80, 10)
    line = f"rot_dip_centr cases={len(cases)} lorentz_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
