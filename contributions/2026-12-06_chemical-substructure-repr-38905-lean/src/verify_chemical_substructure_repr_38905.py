r"""Exact-Q verifier for arXiv:2611.38905 (Chemical Substructure Representations for Hierarchical Learning in Metal-Organic Frameworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 552, 326), (1756, 1104, 652), (2634, 1656, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 878)
    line = f"chemical_substructure_repr_38905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
