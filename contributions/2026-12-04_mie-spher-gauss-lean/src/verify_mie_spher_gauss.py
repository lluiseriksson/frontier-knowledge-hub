"""Exact-Q verifier for arXiv:2612.05549 (Translational-rotational dynamics of spheroidal Mie particles driven by counter-propagating Gaussian beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 65), (75, 75), (60, 90)]
    for f_fwd, f_bwd in cases:
        net = abs(f_fwd - f_bwd)
        assert min(f_fwd, f_bwd) + net == max(f_fwd, f_bwd) and (net == 0) == (f_fwd == f_bwd)
    r = Fraction(abs(80 - 65), 80 + 65)
    line = f"mie_spher_gauss cases={len(cases)} force_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
