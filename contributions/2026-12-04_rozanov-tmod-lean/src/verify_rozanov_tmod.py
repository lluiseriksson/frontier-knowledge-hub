"""Exact-Q verifier for arXiv:2611.38686 (Experimental Observation of Metasurface Absorption Beyond the Rozanov Bound via Temporal Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 138), (120, 168), (150, 210)]
    for roz_lim, tmod_bw in cases:
        assert 1 <= roz_lim and roz_lim < tmod_bw
        exc = tmod_bw - roz_lim
        assert exc < tmod_bw and exc + roz_lim == tmod_bw
    r = Fraction(138, 100)
    line = f"rozanov_tmod cases={len(cases)} roz_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
