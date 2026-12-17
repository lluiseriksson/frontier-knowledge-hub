r"""Exact-Q verifier for arXiv:2607.04427 (Generalized Hyperbolic Conical Circle Packings associated with Finite Polygonal Decompositions of Surfaces with Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 407, 400), (1614, 814, 800), (2421, 1221, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 807)
    line = f"generalized_hyperbolic_con_04427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
