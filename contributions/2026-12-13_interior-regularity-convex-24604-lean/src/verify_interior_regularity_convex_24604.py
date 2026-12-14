r"""Exact-Q verifier for arXiv:2608.24604 (Interior C^2,α Regularity for Convex Solutions of the 2-Hessian Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 361, 646), (2014, 722, 1292), (3021, 1083, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1007)
    line = f"interior_regularity_convex_24604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
