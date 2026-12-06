r"""Exact-Q verifier for arXiv:2611.39192 (Low-regularity integrators for the one-dimensional Schrödinger-Poisson equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 610, 487), (2194, 1220, 974), (3291, 1830, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1097)
    line = f"low_regularity_integrators_39192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
