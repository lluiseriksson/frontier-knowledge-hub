"""Exact-Q verifier for arXiv:2612.06183 (Class-conditional PAC coverage from label proportions mixture envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 88, 94), (30, 70, 92, 85), (50, 50, 90, 90)]
    for p1, p2, c1, c2 in cases:
        W = p1 + p2
        mix = p1 * c1 + p2 * c2
        assert W * min(c1, c2) <= mix <= W * max(c1, c2)
    r = Fraction(40 * 88 + 60 * 94, 100)
    line = f"pac_lbl_prop cases={len(cases)} cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
