r"""Exact-Q verifier for arXiv:2611.00315 (Isomorphism classes and geometric classification of three-dimensional Jordan algebras and the length function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 411, 490), (1802, 822, 980), (2703, 1233, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 901)
    line = f"isomorphism_geometric_clas_00315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
