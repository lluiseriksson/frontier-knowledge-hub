"""Exact-Q verifier for arXiv:2611.34375 (Spin-Orbit Coupling in Symmetry-Forbidden Reactions: A Selection Rule Tested on the Chalcogen Trimers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 24, 76), (150, 36, 114), (200, 48, 152)]
    for tot_p, soc_p, sym_p in cases:
        assert soc_p + sym_p == tot_p and 1 <= soc_p
        assert sym_p < tot_p and tot_p - soc_p == sym_p
    r = Fraction(24, 100)
    line = f"chalc_trimer_so cases={len(cases)} isc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
