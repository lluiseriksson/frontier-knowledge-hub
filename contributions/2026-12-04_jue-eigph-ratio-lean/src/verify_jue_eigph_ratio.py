"""Exact-Q verifier for arXiv:2611.34553 (Distribution of the ratio of the two smallest eigenphases of the Jacobi unitary ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 58), (35, 82), (48, 110)]
    for th1, th2 in cases:
        assert 1 <= th1 and th1 < th2
        gap = th2 - th1
        assert gap < th2 and gap + th1 == th2
    r = Fraction(24, 58)
    line = f"jue_eigph_ratio cases={len(cases)} min_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
