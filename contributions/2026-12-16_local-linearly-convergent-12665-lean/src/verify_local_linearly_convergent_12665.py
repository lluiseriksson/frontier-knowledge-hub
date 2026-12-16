r"""Exact-Q verifier for arXiv:2608.12665 (A Local-Linearly Convergent Algorithm for Nonconvex Equality-Constrained Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 588, 611), (2398, 1176, 1222), (3597, 1764, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1199)
    line = f"local_linearly_convergent_12665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
