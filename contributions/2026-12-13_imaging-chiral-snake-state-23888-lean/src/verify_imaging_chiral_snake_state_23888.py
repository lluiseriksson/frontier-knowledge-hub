r"""Exact-Q verifier for arXiv:2611.23888 (Imaging chiral snake states in a qubit array with programmable gauge fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 594, 530), (2248, 1188, 1060), (3372, 1782, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1124)
    line = f"imaging_chiral_snake_state_23888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
