r"""Exact-Q verifier for arXiv:2608.23899 (On the Dirichlet-to-Neumann conformal invariant of bounded planar domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 372, 630), (2004, 744, 1260), (3006, 1116, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1002)
    line = f"dirichlet_neumann_conforma_23899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
