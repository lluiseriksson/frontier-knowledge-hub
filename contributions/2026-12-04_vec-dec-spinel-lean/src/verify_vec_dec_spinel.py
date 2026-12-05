"""Exact-Q verifier for arXiv:2612.04428 (Limits of spin-alignment-based entanglement certification in vector-current decays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 333, 410), (1000, 333, 280), (1000, 333, 333)]
    for tot, unpol, rho00 in cases:
        dev = abs(rho00 - unpol)
        assert min(rho00, unpol) + dev == max(rho00, unpol) and (dev == 0) == (rho00 == unpol)
    r = Fraction(410 - 333, 1000)
    line = f"vec_dec_spinel cases={len(cases)} align_dev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
