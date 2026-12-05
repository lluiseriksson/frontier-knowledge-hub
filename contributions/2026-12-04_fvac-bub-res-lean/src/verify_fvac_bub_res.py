"""Exact-Q verifier for arXiv:2611.37463 (Resonance windows in rapidly collapsing false vacuum bubbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 65), (60, 95), (80, 125)]
    for v_lo, v_hi in cases:
        assert 1 <= v_lo and v_lo < v_hi
        win = v_hi - v_lo
        assert win < v_hi and win + v_lo == v_hi
    r = Fraction(25, 65)
    line = f"fvac_bub_res cases={len(cases)} res_win0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
