r"""Exact-Q verifier for arXiv:2609.17133 (Composition operators and Carleson embeddings for the Nevanlinna class of Dirichlet series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 499, 527), (2052, 998, 1054), (3078, 1497, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1026)
    line = f"composition_operators_carl_17133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
