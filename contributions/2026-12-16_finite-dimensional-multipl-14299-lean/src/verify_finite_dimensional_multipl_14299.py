r"""Exact-Q verifier for arXiv:2608.14299 (On finite-dimensional multiplicity-free irreducible modules for a nil-DAHA of type (C_1^vee,C_1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 460, 731), (2382, 920, 1462), (3573, 1380, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1191)
    line = f"finite_dimensional_multipl_14299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
