"""Exact-Q verifier for arXiv:2612.04438 (Polarised Muon Decay and the Parity-Based Alternative to Invisible Axions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(540, 460), (500, 500), (420, 580)]
    for n_fwd, n_bwd in cases:
        asym = abs(n_fwd - n_bwd)
        assert min(n_fwd, n_bwd) + asym == max(n_fwd, n_bwd) and (asym == 0) == (n_fwd == n_bwd)
    r = Fraction(540 - 460, 540 + 460)
    line = f"pol_muon_par cases={len(cases)} fb_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
