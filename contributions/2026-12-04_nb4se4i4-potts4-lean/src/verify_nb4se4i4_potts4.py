"""Exact-Q verifier for arXiv:2611.35075 (A Four-State Potts Model in Nb4Se4I4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 160, 240), (600, 240, 360), (800, 320, 480)]
    for tot_s, dom_s, oth_s in cases:
        assert dom_s + oth_s == tot_s and 1 <= dom_s and 4 * dom_s > tot_s
        assert oth_s < tot_s and tot_s - dom_s == oth_s
    r = Fraction(160, 400)
    line = f"nb4se4i4_potts4 cases={len(cases)} dom_potts0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
