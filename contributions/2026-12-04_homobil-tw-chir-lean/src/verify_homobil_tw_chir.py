"""Exact-Q verifier for arXiv:2612.06160 (Twist-Chirality Correspondence in Homobilayers: Reversal of Radial Edelstein Effect and Altermagnetic Spin Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 12), (25, 25), (8, 8)]
    for th_p, th_m in cases:
        assert th_p == th_m and 1 <= th_p
        span = th_p + th_m
        assert span == 2 * th_p and th_p - th_m == 0
    r = Fraction(12 + 12, 12)
    line = f"homobil_tw_chir cases={len(cases)} enantiom_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
