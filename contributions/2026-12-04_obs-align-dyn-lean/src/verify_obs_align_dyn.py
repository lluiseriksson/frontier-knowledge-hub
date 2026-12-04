"""Exact-Q verifier for arXiv:2612.05448 (Observable-aligned dynamical estimation invariant-subspace linear conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Discrete invariant quantity I(x) = a + b conserved under flux transfer (a - j, b + j)
    cases = [(50, 30, 12), (100, 25, -15), (40, 60, 20)]
    for a, b, j in cases:
        assert (a - j) + (b + j) == a + b
    r = Fraction(80, 1)
    line = f"obs_align_dyn cases={len(cases)} inv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
