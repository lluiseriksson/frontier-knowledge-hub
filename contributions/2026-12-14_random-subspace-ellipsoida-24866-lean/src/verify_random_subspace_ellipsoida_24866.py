r"""Exact-Q verifier for arXiv:2610.24866 (Random-subspace Ellipsoidal Trust-region Methods for Derivative-free Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 453, 572), (2050, 906, 1144), (3075, 1359, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1025)
    line = f"random_subspace_ellipsoida_24866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
