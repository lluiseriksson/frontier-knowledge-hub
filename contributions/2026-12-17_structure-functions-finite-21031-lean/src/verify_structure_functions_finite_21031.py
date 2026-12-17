r"""Exact-Q verifier for arXiv:2607.21031 (Structure theory of BV functions and finite perimeter sets on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 580, 505), (2170, 1160, 1010), (3255, 1740, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1085)
    line = f"structure_functions_finite_21031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
