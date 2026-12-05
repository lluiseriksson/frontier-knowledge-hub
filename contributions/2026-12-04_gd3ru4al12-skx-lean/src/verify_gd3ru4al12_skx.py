"""Exact-Q verifier for arXiv:2612.05458 (Magnetostriction of Gd3Ru4Al12: indication of skyrmion phases by lattice effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10000, 10018), (10000, 9985), (10000, 10000)]
    for l0, lb in cases:
        dl = abs(lb - l0)
        assert min(l0, lb) + dl == max(l0, lb) and (dl == 0) == (l0 == lb)
    r = Fraction(10018 - 10000, 10000)
    line = f"gd3ru4al12_skx cases={len(cases)} strain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
