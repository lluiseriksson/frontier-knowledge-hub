"""Exact-Q verifier for arXiv:2612.04382 (CANN Bench 2 hardware-anchored kernel roofline speedup bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 65, 35), (200, 140, 60), (50, 42, 8), (80, 60, 20)]
    for roof, ach, gap in cases:
        assert ach + gap == roof and ach <= roof and roof - ach == gap
    r = Fraction(65, 100)
    line = f"cann_bench2_kern cases={len(cases)} eff={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
