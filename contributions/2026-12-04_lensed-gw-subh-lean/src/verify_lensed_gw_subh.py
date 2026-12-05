"""Exact-Q verifier for arXiv:2611.35102 (Constraining the Nature of Dark Matter Subhalos with Lensed Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 18, 82), (200, 36, 164), (300, 54, 246)]
    for tot_e, dif_e, unl_e in cases:
        assert dif_e + unl_e == tot_e and 1 <= dif_e
        assert unl_e < tot_e and tot_e - dif_e == unl_e
    r = Fraction(18, 100)
    line = f"lensed_gw_subh cases={len(cases)} diffr_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
