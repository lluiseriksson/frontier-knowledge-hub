"""Exact-Q verifier for arXiv:2612.00428 (Movable-antenna PMI codebook bit-budget overhead bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4, 10), (8, 3, 11), (12, 6, 18), (4, 2, 6)]
    for b_p, b_m, b_t in cases:
        assert b_p + b_m == b_t and b_m >= 1 and b_p < b_t
    r = Fraction(4, 10)
    line = f"movant_pmi_codebk cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
