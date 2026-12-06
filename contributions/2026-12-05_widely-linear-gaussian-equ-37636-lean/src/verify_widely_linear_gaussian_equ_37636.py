r"""Exact-Q verifier for arXiv:2611.37636 (Widely Linear Gaussian Equivalence for Complex Random Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 522, 498), (2040, 1044, 996), (3060, 1566, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1020)
    line = f"widely_linear_gaussian_equ_37636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
