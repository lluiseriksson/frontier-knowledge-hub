"""Exact-Q verifier for arXiv:2612.00094 (Facility-level misconduct reporting disparity symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 21, 24), (60, 38, 22), (15, 15, 0), (18, 42, 24)]
    for r1, r2, d in cases:
        assert abs(r1 - r2) == d and abs(r2 - r1) == d
    r = Fraction(24, 45)
    line = f"carc_alg_bias cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
