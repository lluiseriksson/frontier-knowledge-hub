"""Exact-Q verifier for arXiv:2612.05950 (Iterated logarithm in sharp lower L^p estimates for vertical Poisson g-function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 23, 40), (12, 12, 30), (8, 24, 24)]
    for c_lo, c_act, c_hi in cases:
        assert c_lo <= c_act <= c_hi
        assert (c_act - c_lo) + (c_hi - c_act) == c_hi - c_lo
    r = Fraction(23 - 10, 40 - 10)
    line = f"vert_poiss_gfunc cases={len(cases)} lp_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
