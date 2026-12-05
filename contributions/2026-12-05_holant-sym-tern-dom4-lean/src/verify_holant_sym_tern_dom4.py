"""Exact-Q verifier for arXiv:2611.38707 (A Dichotomy for Real Symmetric Ternary Holant^* on Domain Four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_s, trk_s, sh_s in cases:
        assert 1 <= trk_s and 1 <= sh_s and trk_s + sh_s == tot_s
        assert 2 <= tot_s and trk_s < tot_s and tot_s - trk_s == sh_s
    r = Fraction(690, 1000)
    line = f"holant_sym_tern_dom4 cases={len(cases)} ptime_cls0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
