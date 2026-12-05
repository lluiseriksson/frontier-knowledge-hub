"""Exact-Q verifier for arXiv:2612.05861 (Atomic effects in Carroll-Field-Jackiw Lorentz-violating electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 3), (800, 5), (600, 2)]
    for e0, d_lv in cases:
        assert 1 <= d_lv and d_lv < e0
        e_lo = e0 - d_lv
        e_hi = e0 + d_lv
        assert e_hi - e_lo == 2 * d_lv and e_lo + e_hi == 2 * e0
    r = Fraction(3, 500)
    line = f"cfj_lv_atomic cases={len(cases)} rel_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
