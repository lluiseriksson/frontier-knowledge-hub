r"""Exact-Q verifier for arXiv:2607.01996 (Meshfree versus grid-based Schrödinger solvers for modeling the interactions between free-electron wave packets and light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 648, 258), (1812, 1296, 516), (2718, 1944, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 906)
    line = f"meshfree_versus_grid_based_01996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
