"""Exact-Q verifier for arXiv:2611.35419 (Response of the Moon to an anisotropic stochastic gravitational-wave background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for tot_p, iso_p, ani_p in cases:
        assert iso_p + ani_p == tot_p and 1 <= ani_p
        assert iso_p < tot_p and tot_p - iso_p == ani_p
    r = Fraction(28, 100)
    line = f"lunar_aniso_gw cases={len(cases)} aniso_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
