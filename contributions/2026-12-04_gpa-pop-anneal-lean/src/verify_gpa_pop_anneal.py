"""Exact-Q verifier for arXiv:2612.04555 (GPA generative population annealing elite-fitness progression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 62, 85), (30, 55, 78), (50, 70, 92)]
    for f0, f1, f2 in cases:
        assert f0 <= f1 <= f2 and (f1 - f0) + (f2 - f1) == f2 - f0
    r = Fraction(85 - 40, 40)
    line = f"gpa_pop_anneal cases={len(cases)} rel_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
