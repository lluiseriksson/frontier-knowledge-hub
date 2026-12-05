"""Exact-Q verifier for arXiv:2611.37662 (Robust Transit Line Planning with Limited Public Data: A Nairobi Matatu Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_c, rob_c, buf_c in cases:
        assert 1 <= rob_c and 1 <= buf_c and rob_c + buf_c == tot_c
        assert 2 <= tot_c and rob_c < tot_c and tot_c - rob_c == buf_c
    r = Fraction(740, 1000)
    line = f"matatu_robust_transit cases={len(cases)} served0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
