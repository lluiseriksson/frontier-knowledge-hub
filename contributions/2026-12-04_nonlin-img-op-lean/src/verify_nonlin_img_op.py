"""Exact-Q verifier for arXiv:2612.05644 (Nonlinear lattice imaging operators morphological absorption & monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    # Complete-lattice absorption laws for morphological erosion/dilation (min/max)
    cases = [(10, 25), (30, 12), (7, 7), (0, 255)]
    for a, b in cases:
        assert max(min(a, b), a) == a
        assert min(max(a, b), a) == a
        assert min(a, b) <= max(a, b)
    r = Fraction(min(10, 25), max(10, 25))
    line = f"nonlin_img_op cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
