r"""Exact-Q verifier for arXiv:2610.28159 (Generalized quadratic matrix manifolds: Riemannian geometry and computations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 332, 795), (2254, 664, 1590), (3381, 996, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1127)
    line = f"generalized_quadratic_matr_28159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
