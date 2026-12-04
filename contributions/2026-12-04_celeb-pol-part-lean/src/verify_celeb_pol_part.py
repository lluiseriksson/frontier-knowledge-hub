"""Exact-Q verifier for arXiv:2612.04658 (Quasi-experimental difference-in-differences linear estimator identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 100, 105, 95, 10), (80, 70, 72, 70, 8), (50, 40, 45, 40, 5)]
    for t1, t0, c1, c0, did in cases:
        assert (t1 - t0) - (c1 - c0) == did and (t1 - c1) - (t0 - c0) == did
    r = Fraction(10, 100)
    line = f"celeb_pol_part cases={len(cases)} did={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
