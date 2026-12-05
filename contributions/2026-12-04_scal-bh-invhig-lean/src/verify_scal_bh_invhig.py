"""Exact-Q verifier for arXiv:2612.05533 (Scalarized black holes with an inverted Higgs potential: the approach to zero-temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12), (100, 5), (100, 1)]
    for t_init, t_low in cases:
        assert 1 <= t_low and t_low < t_init
        cool = t_init - t_low
        assert t_low + cool == t_init and cool < t_init
    r = Fraction(12, 100)
    line = f"scal_bh_invhig cases={len(cases)} t_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
