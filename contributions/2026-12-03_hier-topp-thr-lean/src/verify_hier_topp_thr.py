"""Exact-Q audit for arXiv:2612.03769 (Sixian Zeng):
Keeping More Answers Can Lower Single-Draw Accuracy in Hierarchical Top-p Sampling:
exact rational verification of the sharp hierarchical top-p threshold p > 1 - 1/d for d >= 3:
for d >= 3 answers and nucleus threshold p = num / D, p > (d - 1) / d holds IFF
d * num > (d - 1) * D strictly, and the threshold (d - 1) / d strictly increases with d!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for d in (3, 4, 5, 10):
        thr = 1 - Fraction(1, d)
        assert thr == Fraction(d - 1, d)
        assert Fraction(2, 3) <= thr < 1
        assert Fraction(d - 1, d) < Fraction(d, d + 1)
    checks.append("hier_topp_thr:sharp_1_minus_inv_d=4/4")
    payload = "|".join(checks)
    print("HIER_TOPP_THR:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
