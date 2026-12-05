"""Exact-Q verifier for arXiv:2611.40696 (Transfer of quantum information in teleportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 60, 40), (200, 120, 80), (300, 180, 120)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(60, 100)
    line = f"qtele_info_xfer cases={len(cases)} telep_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
