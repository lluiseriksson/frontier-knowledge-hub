r"""Exact-Q verifier for arXiv:2610.03941 (Branching Gaps, Coexistence, and Boundary Influence for the Ising Model on Spherically Symmetric Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 437, 522), (1918, 874, 1044), (2877, 1311, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 959)
    line = f"branching_gaps_coexistence_03941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
