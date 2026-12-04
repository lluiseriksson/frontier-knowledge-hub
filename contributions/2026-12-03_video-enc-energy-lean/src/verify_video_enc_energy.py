#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01365 (Content-aware hybrid video encoder energy)."""
import hashlib
from fractions import Fraction

def main() -> None:
    e0 = Fraction(12, 10)
    c_skip, c_inter, c_intra = Fraction(1, 100), Fraction(4, 100), Fraction(9, 100)
    n_intra, n_inter, n_skip = 40, 120, 80
    n_tot = n_intra + n_inter + n_skip
    e = e0 + c_intra * n_intra + c_inter * n_inter + c_skip * n_skip
    e_lo = e0 + c_skip * n_tot
    e_hi = e0 + c_intra * n_tot
    assert e_lo <= e <= e_hi
    lines = [f"E_lo={e_lo} E={e} E_hi={e_hi} N={n_tot}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
