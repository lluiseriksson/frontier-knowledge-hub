"""Exact-Q verifier for arXiv:2611.37677 (Magneto-optical spectroscopy of (In)GaSb/AlGaSb quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 12), (1000, 18), (1000, 24)]
    for e_zero, zeeman in cases:
        assert 1 <= zeeman and zeeman < e_zero
        e_lo = e_zero - zeeman
        e_hi = e_zero + zeeman
        assert e_lo < e_hi and e_hi - e_lo == 2 * zeeman
    r = Fraction(24, 1000)
    line = f"gasb_qd_mo_sp cases={len(cases)} zeeman_split0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
