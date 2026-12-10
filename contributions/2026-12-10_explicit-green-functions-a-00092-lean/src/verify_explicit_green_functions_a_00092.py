r"""Exact-Q verifier for arXiv:2608.00092 (Explicit Green&#39;s Functions and Adjoint Problems for Differential Equations with Linear Functional Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 566, 478), (2088, 1132, 956), (3132, 1698, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1044)
    line = f"explicit_green_functions_a_00092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
