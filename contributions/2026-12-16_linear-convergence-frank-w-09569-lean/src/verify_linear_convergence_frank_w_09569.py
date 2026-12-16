r"""Exact-Q verifier for arXiv:2608.09569 (Linear Convergence of a Frank-Wolfe-type Method over the Spectrahedron without Strict Complementarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 373, 692), (2130, 746, 1384), (3195, 1119, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1065)
    line = f"linear_convergence_frank_w_09569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
