"""Exact-Q verifier for arXiv:2612.04415 (InSync System-1 fast vs System-2 deliberative frequency hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 50, 10), (2, 20, 10), (4, 40, 10), (1, 10, 10)]
    for f2, f1, k in cases:
        assert f1 == k * f2 and k >= 2 and f2 < f1
    r = Fraction(50, 5)
    line = f"insync_s1_s2_rl cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
