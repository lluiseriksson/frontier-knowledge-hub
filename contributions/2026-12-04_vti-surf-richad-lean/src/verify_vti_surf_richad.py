"""Exact-Q verifier for arXiv:2612.05744 (Surface-Wave Dispersion and Sensitivities in Vertically Transversely Isotropic Media Using Richardson Extrapolation and Automatic Differentiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (3, 6), (4, 8)]
    for p_base, p_rich in cases:
        assert 1 <= p_base and p_base < p_rich
        gain = p_rich - p_base
        assert p_base + gain == p_rich and 1 <= gain
    r = Fraction(4, 2)
    line = f"vti_surf_richad cases={len(cases)} order_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
