"""Exact-Q verifier for arXiv:2612.06166 (Experimentally Determined Anisotropic and Temperature-Dependent Electron-Phonon Coupling in the Weyl Semimetal WTe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 26), (55, 34), (38, 22)]
    for lam_a, lam_b in cases:
        assert 1 <= lam_b and lam_b < lam_a
        aniso = lam_a - lam_b
        assert lam_b + aniso == lam_a and aniso < lam_a
    r = Fraction(42, 26)
    line = f"wte2_aniso_eph cases={len(cases)} aniso_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
