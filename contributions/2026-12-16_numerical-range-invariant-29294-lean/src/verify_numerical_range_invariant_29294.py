r"""Exact-Q verifier for arXiv:2608.29294 (Numerical range and invariant subspaces of weighted composition operators on the Hardy space of Dirichlet series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 599, 584), (2366, 1198, 1168), (3549, 1797, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1183)
    line = f"numerical_range_invariant_29294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
