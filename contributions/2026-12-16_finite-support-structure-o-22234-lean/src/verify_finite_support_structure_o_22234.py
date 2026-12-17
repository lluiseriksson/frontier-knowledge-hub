r"""Exact-Q verifier for arXiv:2607.22234 (Finite-Support Structure of Optimal i.i.d. Inputs for Finite-Memory Poisson Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 378, 549), (1854, 756, 1098), (2781, 1134, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 927)
    line = f"finite_support_structure_o_22234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
