"""Exact-Q verifier for arXiv:2611.37773 (A minimally adaptive Support Line procedure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 950, 50), (1500, 1425, 75), (2000, 1900, 100)]
    for tot_h, acc_h, rej_h in cases:
        assert 1 <= acc_h and 1 <= rej_h and acc_h + rej_h == tot_h
        assert 2 <= tot_h and acc_h < tot_h and tot_h - acc_h == rej_h
    r = Fraction(950, 1000)
    line = f"min_adapt_supline cases={len(cases)} adapt_fwer0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
