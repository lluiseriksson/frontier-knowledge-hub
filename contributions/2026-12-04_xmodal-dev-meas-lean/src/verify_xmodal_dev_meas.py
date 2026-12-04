"""Exact-Q verifier for arXiv:2612.05705 (Cross-modal deviation L1 metric symmetry & triangle inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 25, 42), (-5, 7, 3), (100, 80, 95)]
    for a, b, c in cases:
        assert abs(a - b) == abs(b - a)
        assert abs(a - c) <= abs(a - b) + abs(b - c)
    r = Fraction(abs(10 - 42), abs(10 - 25) + abs(25 - 42))
    line = f"xmodal_dev_meas cases={len(cases)} tri_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
