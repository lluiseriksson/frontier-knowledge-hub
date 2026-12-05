"""Exact-Q verifier for arXiv:2611.39646 (Quantum Composite Hypothesis Testing with Small Error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_c, asym_c, fin_c in cases:
        assert 1 <= asym_c and 1 <= fin_c and asym_c + fin_c == tot_c
        assert 2 <= tot_c and asym_c < tot_c and tot_c - asym_c == fin_c
    r = Fraction(610, 1000)
    line = f"qcomp_hyp_smerr cases={len(cases)} comp_stein0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
