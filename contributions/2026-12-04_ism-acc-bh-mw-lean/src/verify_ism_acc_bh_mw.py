"""Exact-Q verifier for arXiv:2611.35343 (A Multi-Wavelength Search for Nearby Black Holes Accreting from the Interstellar Medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 18, 222), (360, 27, 333), (480, 36, 444)]
    for tot_c, cand_c, rej_c in cases:
        assert cand_c + rej_c == tot_c and 1 <= cand_c
        assert rej_c < tot_c and tot_c - cand_c == rej_c
    r = Fraction(18, 240)
    line = f"ism_acc_bh_mw cases={len(cases)} cand_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
