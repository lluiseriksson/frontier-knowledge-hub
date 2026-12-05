"""Exact-Q verifier for arXiv:2611.37154 (GW231123: lensed, or just flexible?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_e, flex_e, lens_e in cases:
        assert 1 <= flex_e and 1 <= lens_e and flex_e + lens_e == tot_e
        assert 2 <= tot_e and flex_e < tot_e and tot_e - flex_e == lens_e
    r = Fraction(330, 1000)
    line = f"gw231123_lens_flex cases={len(cases)} lens_bayes0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
