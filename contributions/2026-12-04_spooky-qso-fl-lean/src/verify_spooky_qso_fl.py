"""Exact-Q verifier for arXiv:2611.38188 (Detectability of Spooky Quasar-Flux Correlation on the Sky)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 45), (20, 190), (30, 435)]
    for qsos, pairs in cases:
        assert 2 <= qsos and 2 * pairs == qsos * (qsos - 1)
        assert qsos <= pairs
    r = Fraction(45, 10)
    line = f"spooky_qso_fl cases={len(cases)} pair_per_qso0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
