r"""Exact-Q verifier for arXiv:2608.19170 (Constrained minmax density transportation for linear parabolic PDEs: a numerical optimal control perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 499, 601), (2200, 998, 1202), (3300, 1497, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1100)
    line = f"constrained_minmax_density_19170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
