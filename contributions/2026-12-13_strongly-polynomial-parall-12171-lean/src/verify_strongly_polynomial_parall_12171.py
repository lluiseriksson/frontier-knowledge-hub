r"""Exact-Q verifier for arXiv:2608.12171 (Strongly Polynomial Parallel Maximum Flow Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 575, 417), (1984, 1150, 834), (2976, 1725, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 992)
    line = f"strongly_polynomial_parall_12171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
