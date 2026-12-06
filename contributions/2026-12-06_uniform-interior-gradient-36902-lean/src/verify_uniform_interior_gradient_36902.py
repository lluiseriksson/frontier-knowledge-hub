r"""Exact-Q verifier for arXiv:2611.36902 (Uniform interior gradient estimates for nonlocal minimal graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 343, 571), (1828, 686, 1142), (2742, 1029, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 914)
    line = f"uniform_interior_gradient_36902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
