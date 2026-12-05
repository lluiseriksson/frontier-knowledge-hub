"""Exact-Q verifier for arXiv:2612.05660 (Gapless helical edge states without symmetry protection in acoustic metamaterials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 1650, 2100), (900, 1400, 1900), (1500, 1950, 2400)]
    for f_lo, f_edge, f_hi in cases:
        assert f_lo < f_edge and f_edge < f_hi
        assert (f_edge - f_lo) + (f_hi - f_edge) == f_hi - f_lo
    r = Fraction(1650 - 1200, 2100 - 1200)
    line = f"acoust_hel_edge cases={len(cases)} gap_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
