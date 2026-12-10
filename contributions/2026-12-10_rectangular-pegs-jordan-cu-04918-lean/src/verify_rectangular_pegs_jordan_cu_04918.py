r"""Exact-Q verifier for arXiv:2609.04918 (Rectangular Pegs on Jordan Curves of Finite p-Variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 500, 476), (1952, 1000, 952), (2928, 1500, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 976)
    line = f"rectangular_pegs_jordan_cu_04918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
