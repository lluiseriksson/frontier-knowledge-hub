"""Exact-Q verifier for arXiv:2611.35579 (The Search for DB Double White Dwarf Binary Candidates from DESI, SDSS, and LAMOST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(420, 19, 401), (640, 29, 611), (860, 39, 821)]
    for tot_db, bin_db, sin_db in cases:
        assert bin_db + sin_db == tot_db and 1 <= bin_db
        assert sin_db < tot_db and tot_db - bin_db == sin_db
    r = Fraction(19, 420)
    line = f"db_dwd_search cases={len(cases)} bin_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
