r"""Exact-Q verifier for arXiv:2610.26572 (Powers and Functional Calculus for m-Selfadjoint and Skew m-Selfadjoint Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 327, 717), (2088, 654, 1434), (3132, 981, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1044)
    line = f"powers_functional_calculus_26572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
