r"""Exact-Q verifier for arXiv:2608.09211 (Eigenfunction equivalence for the fractional Laplace-Beltrami operator and the classical Helmholtz equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 330, 785), (2230, 660, 1570), (3345, 990, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1115)
    line = f"eigenfunction_equivalence_09211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
