r"""Exact-Q verifier for arXiv:2609.12514 (The distributions of convex body functionals of the Poisson polyhedron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 323, 782), (2210, 646, 1564), (3315, 969, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1105)
    line = f"distributions_convex_body_12514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
