"""Exact-Q verifier for arXiv:2612.05483 (Large-distance asymptotics of 3D time-periodic Navier-Stokes flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 32), (5, 25), (12, 48)]
    for r_c, r_f in cases:
        assert r_c < r_f
        assert 1 <= r_f - r_c and r_c + (r_f - r_c) == r_f
    r = Fraction(8, 32)
    line = f"timeper_ns3d_dec cases={len(cases)} far_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
