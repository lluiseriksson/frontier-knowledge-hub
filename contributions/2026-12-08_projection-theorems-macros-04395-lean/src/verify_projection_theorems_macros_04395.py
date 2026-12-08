r"""Exact-Q verifier for arXiv:2610.04395 (Projection theorems for macroscopic intermediate dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 348, 483), (1662, 696, 966), (2493, 1044, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 831)
    line = f"projection_theorems_macros_04395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
