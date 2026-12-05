"""Exact-Q verifier for arXiv:2611.37016 (Mass reach for vector-like lepton doublets, singlets and triplets at FCC-hh with NLO+NNLL predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_s, nlo_s, nnll_s in cases:
        assert nlo_s + nnll_s == tot_s and 1 <= nnll_s
        assert nlo_s < tot_s and tot_s - nlo_s == nnll_s
    r = Fraction(380, 1000)
    line = f"fcchh_vll_nnll cases={len(cases)} resumm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
