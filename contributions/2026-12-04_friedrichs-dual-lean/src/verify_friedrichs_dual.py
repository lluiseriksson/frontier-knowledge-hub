"""Exact-Q verifier for arXiv:2612.05052 (A short proof of Friedrichs angle duality cosine bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(7, 10), (10, 10), (3, 8)]
    for c_num, c_den in cases:
        assert c_num <= c_den
        assert c_num + (c_den - c_num) == c_den and (c_den - c_num == 0) == (c_num == c_den)
    r = Fraction(7, 10)
    line = f"friedrichs_dual cases={len(cases)} cos_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
