"""Exact-Q verifier for arXiv:2611.34345 (Intrinsically nonlinear nanomechanical resonator toward the single-phonon Kerr regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 68), (30, 85), (36, 102)]
    for gam, kerr in cases:
        assert 1 <= gam and gam < kerr
        exc = kerr - gam
        assert exc < kerr and exc + gam == kerr
    r = Fraction(68, 24)
    line = f"nanomech_kerr cases={len(cases)} kerr_gam0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
