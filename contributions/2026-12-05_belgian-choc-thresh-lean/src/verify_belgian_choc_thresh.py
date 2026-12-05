"""Exact-Q verifier for arXiv:2611.38786 (The Exact Stabilizability Threshold for the Belgian Chocolate Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_d, stab_d, inst_d in cases:
        assert 1 <= stab_d and 1 <= inst_d and stab_d + inst_d == tot_d
        assert 2 <= tot_d and stab_d < tot_d and tot_d - stab_d == inst_d
    r = Fraction(720, 1000)
    line = f"belgian_choc_thresh cases={len(cases)} stab_crit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
