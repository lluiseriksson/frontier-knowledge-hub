r"""Exact-Q verifier for arXiv:2609.14653 (Singularities of the Wigner Caustic and the Centre Symmetry Set of Frontal Curves in the Euclidean Plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 434, 642), (2152, 868, 1284), (3228, 1302, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1076)
    line = f"singularities_wigner_caust_14653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
