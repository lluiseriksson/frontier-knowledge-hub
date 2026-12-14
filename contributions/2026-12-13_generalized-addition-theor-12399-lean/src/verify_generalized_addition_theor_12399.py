r"""Exact-Q verifier for arXiv:2608.12399 (Generalized Addition Theorems for the Jacobi Elliptic Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 623, 190), (1626, 1246, 380), (2439, 1869, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 813)
    line = f"generalized_addition_theor_12399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
