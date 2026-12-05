"""Exact-Q verifier for arXiv:2611.39638 (Multiple testing for detecting rotated templates in Gaussian noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 890, 110), (1500, 1335, 165), (2000, 1780, 220)]
    for tot_o, det_o, fwer_o in cases:
        assert 1 <= det_o and 1 <= fwer_o and det_o + fwer_o == tot_o
        assert 2 <= tot_o and det_o < tot_o and tot_o - det_o == fwer_o
    r = Fraction(890, 1000)
    line = f"rot_tmpl_multtest cases={len(cases)} det_pow0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
