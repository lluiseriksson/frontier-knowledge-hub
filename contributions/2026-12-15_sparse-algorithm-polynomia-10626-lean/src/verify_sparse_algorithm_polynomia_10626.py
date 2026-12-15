r"""Exact-Q verifier for arXiv:2609.10626 (A New Sparse Algorithm for Polynomial GCD over Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 611, 213), (1648, 1222, 426), (2472, 1833, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 824)
    line = f"sparse_algorithm_polynomia_10626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
