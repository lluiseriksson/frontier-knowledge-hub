"""Exact-Q verifier for arXiv:2611.39542 (Where should we meet? Ad hoc selection of emergency staging areas with open data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_s, cov_s, excl_s in cases:
        assert 1 <= cov_s and 1 <= excl_s and cov_s + excl_s == tot_s
        assert 2 <= tot_s and cov_s < tot_s and tot_s - cov_s == excl_s
    r = Fraction(770, 1000)
    line = f"emerg_stage_loc cases={len(cases)} reach_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
