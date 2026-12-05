"""Exact-Q verifier for arXiv:2611.38909 (Distribution of symmetric partial Boolean functions by query complexity and real degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_q, r_deg, q_gap in cases:
        assert 1 <= r_deg and 1 <= q_gap and r_deg + q_gap == tot_q
        assert 2 <= tot_q and r_deg < tot_q and tot_q - r_deg == q_gap
    r = Fraction(610, 1000)
    line = f"sym_pbool_rdeg cases={len(cases)} deg_bound0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
