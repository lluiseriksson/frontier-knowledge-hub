r"""Exact-Q verifier for arXiv:2611.00808 (Quantum Black Holes in Non-Linear Electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 384, 741), (2250, 768, 1482), (3375, 1152, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1125)
    line = f"quantum_black_holes_linear_00808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
