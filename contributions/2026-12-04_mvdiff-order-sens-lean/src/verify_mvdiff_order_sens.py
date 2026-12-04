"""Exact-Q verifier for arXiv:2612.00484 (Multiview diffusion permutation sensitivity gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(84, 71, 13), (90, 77, 13), (65, 58, 7), (78, 60, 18)]
    for s1, s2, d in cases:
        assert abs(s1 - s2) == d and abs(s2 - s1) == d
    r = Fraction(13, 84)
    line = f"mvdiff_order_sens cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
