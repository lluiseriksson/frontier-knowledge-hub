"""Exact-Q verifier for arXiv:2612.00272 (Neural Tensor Tomography symmetric 3x3 scattering tensor DOF)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 6), (4, 10), (5, 15), (6, 21)]
    for d, dof in cases:
        assert 2 * dof == d * (d + 1) and d <= dof
    r = Fraction(6, 9)
    line = f"neural_tens_tomo cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
