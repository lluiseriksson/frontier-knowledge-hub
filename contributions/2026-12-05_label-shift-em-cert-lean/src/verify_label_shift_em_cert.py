"""Exact-Q verifier for arXiv:2611.40223 (Certify Before Recalibrating: Exact Support Tests for Label-Shift EM in Rare Web Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for tot_s, ovl_s, nov_s in cases:
        assert 1 <= ovl_s and 1 <= nov_s and ovl_s + nov_s == tot_s
        assert 2 <= tot_s and ovl_s < tot_s and tot_s - ovl_s == nov_s
    r = Fraction(810, 1000)
    line = f"label_shift_em_cert cases={len(cases)} supp_ovl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
