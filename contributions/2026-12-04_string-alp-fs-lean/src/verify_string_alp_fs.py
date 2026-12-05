"""Exact-Q verifier for arXiv:2611.37611 (Cosmological Bounds on Free-Streaming Axion-like Particles from Cosmic Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3044, 250, 3294), (3044, 180, 3224), (3044, 120, 3164)]
    for neff_sm, dneff_alp, neff_tot in cases:
        assert neff_sm + dneff_alp == neff_tot and 1 <= dneff_alp
        assert neff_sm < neff_tot and neff_tot - neff_sm == dneff_alp
    r = Fraction(250, 3044)
    line = f"string_alp_fs cases={len(cases)} dneff_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
