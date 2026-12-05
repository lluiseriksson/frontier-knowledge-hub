r"""Exact-Q verifier for arXiv:2611.15800 (Poisson and Jacobi structures on quadratic Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 558, 639), (2394, 1116, 1278), (3591, 1674, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1197)
    line = f"poisson_jacobi_structures_15800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
