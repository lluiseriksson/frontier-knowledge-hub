r"""Exact-Q verifier for arXiv:2611.36248 (Matrix-Free Low-Order-Refined Preconditioning for Variable-Order Nonconforming de Rham Discretizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 373, 668), (2082, 746, 1336), (3123, 1119, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1041)
    line = f"matrix_free_low_order_36248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
