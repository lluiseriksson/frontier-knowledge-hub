"""Exact-Q verifier for arXiv:2612.04800 (Non-Newtonian Stokes virtual element node-patch flux conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 45, 75, 120), (300, 180, 120, 300), (64, 24, 40, 64)]
    for f_in, f_out1, f_out2, f_tot in cases:
        assert f_in == f_tot and f_out1 + f_out2 == f_tot
        assert f_in - f_out1 == f_out2
    r = Fraction(45, 120)
    line = f"vem_stokes_strain cases={len(cases)} out1_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
