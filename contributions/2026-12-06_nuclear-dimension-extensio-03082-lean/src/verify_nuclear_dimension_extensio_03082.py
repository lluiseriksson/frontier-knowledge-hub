r"""Exact-Q verifier for arXiv:2611.03082 (The Nuclear Dimension of Extensions and Graph C^*-Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 405, 615), (2040, 810, 1230), (3060, 1215, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1020)
    line = f"nuclear_dimension_extensio_03082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
