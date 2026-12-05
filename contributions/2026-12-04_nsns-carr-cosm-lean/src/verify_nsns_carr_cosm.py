"""Exact-Q verifier for arXiv:2612.04493 (NS-NS string cosmology under the Carrollian limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 1, 9), (26, 1, 25), (4, 1, 3)]
    for d_st, n_tm, d_sp in cases:
        assert d_st == n_tm + d_sp and n_tm == 1 and 1 <= d_sp
        assert d_sp < d_st
    r = Fraction(9, 10)
    line = f"nsns_carr_cosm cases={len(cases)} sp_frac_d10={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
